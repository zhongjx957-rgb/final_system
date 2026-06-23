"""LLM 智能助手 - Text-to-SQL 模式"""
import json
import os
import re
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

from dotenv import load_dotenv
from fastapi import APIRouter
from openai import OpenAI
from pydantic import BaseModel
from sqlalchemy import text

from config.db_config import engine

load_dotenv()

api_key = os.environ.get("DEEPSEEK_API_KEY")
client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com") if api_key else None

router = APIRouter(prefix="/api", tags=["AI 助手"])


class ChatRequest(BaseModel):
    message: str
    history: list[dict] | None = None


class ChatResponse(BaseModel):
    reply: str


# ── 数据库 Schema 提取 ────────────────────────────────────────

TABLE_COMMENTS = {
    "material_type": "物料类型配置表（金属、塑料、电子元件等分类）",
    "currency": "币别配置表（人民币、美元等）",
    "region": "地区配置表（中国、美国等）",
    "unit": "单位配置表（千克、克、件等）",
    "parts": "零件主数据表（核心业务对象）",
    "bom": "BOM物料清单（父零件→子零件组成关系）",
    "cost_items": "成本项表（材料成本、制造成本、总成本等）",
}

RELATIONS = [
    "parts.material_type_id → material_type.id",
    "bom.parent_part_id → parts.id",
    "bom.child_part_id → parts.id",
    "cost_items.part_id → parts.id",
    "cost_items.currency_id → currency.id",
]


def fetch_schema() -> str:
    """从数据库读取真实表结构，生成 Schema 描述"""
    lines = ["## 数据库 Schema\n"]
    for table_name, comment in TABLE_COMMENTS.items():
        lines.append(f"### `{table_name}` — {comment}")
        try:
            with engine.connect() as conn:
                rows = conn.execute(text(f"DESCRIBE `{table_name}`")).fetchall()
            for row in rows:
                field, dtype, *_ = row
                lines.append(f"  - `{field}` {dtype}")
        except Exception:
            lines.append(f"  - (无法读取)")
        lines.append("")

    lines.append("### 外键关系")
    for r in RELATIONS:
        lines.append(f"  - {r}")
    lines.append("")

    lines.append("### 成本计算规则")
    lines.append("""
- 单个零件（无 BOM 子项）:
  · manufacturing_cost = material_cost × 20%
  · overhead_cost = (material_cost + manufacturing_cost) × 10%
  · total_cost = material_cost + manufacturing_cost + overhead_cost
- 组装零件（有 BOM 子项）:
  · material_cost = Σ(子件 total_cost × 用量)，递归
  · manufacturing_cost = 用户录入的组装费（非自动计算）
  · overhead_cost = 0
  · total_cost = material_cost + manufacturing_cost
""")

    return "\n".join(lines)


DB_SCHEMA = fetch_schema()


def build_sql_gen_prompt(question: str) -> str:
    """构建 SQL 生成提示"""
    return f"""你是一个 MySQL 专家，请根据以下数据库 Schema，将用户的问题转成 SQL 查询语句。

{DB_SCHEMA}

要求：
1. 只生成 SELECT 查询语句（不允许 INSERT/UPDATE/DELETE/DROP/ALTER）
2. 如果问题与数据库无关（如打招呼、闲聊），回复「NO_SQL:你的回答」
3. SQL 只写一行（便于解析），不加注释
4. 直接输出 SQL，不要用 markdown 代码块包裹
5. 表名参考外键关系做 JOIN 查询
6. 成本相关问题记得用 cost_items 表

用户问题：{question}

SQL："""


def build_answer_prompt(question: str, sql: str, results: list[dict]) -> str:
    """构建结果回答提示"""
    if not results:
        return f"""用户问：{question}
对应的 SQL：{sql}
查询结果：没有找到相关数据。

请告诉用户没有找到匹配的数据，并建议他可以问哪些类似问题。"""

    return f"""用户问：{question}
对应的 SQL：{sql}
查询结果（共 {len(results)} 条）：
{json.dumps(results, ensure_ascii=False, indent=2)}

请用中文简洁自然地回答用户的问题，基于查询结果给出准确信息。如果结果是数字或金额，请保持数值准确。"""


def is_safe_select(sql: str) -> bool:
    """安全检查：只允许 SELECT 语句"""
    cleaned = sql.strip().strip(";").strip()
    # 只允许以 SELECT 开头
    return bool(re.match(r'^\s*SELECT\b', cleaned, re.IGNORECASE))


def serialize_value(v):
    """将非 JSON 可序列化类型转为字符串"""
    if v is None:
        return None
    if isinstance(v, (int, float, bool)):
        return v
    if isinstance(v, (datetime, date)):
        return v.isoformat()
    if isinstance(v, Decimal):
        return float(v)
    return str(v)


def execute_sql(sql: str) -> list[dict]:
    """执行 SQL 并返回 [{col: value}, ...]（JSON 安全）"""
    try:
        with engine.connect() as conn:
            result = conn.execute(text(sql))
            columns = result.keys()
            rows = result.fetchmany(50)
            return [
                {col: serialize_value(row[idx]) for idx, col in enumerate(columns)}
                for row in rows
            ]
    except Exception as e:
        raise RuntimeError(f"SQL 执行失败: {e}")


def call_llm(system_prompt: str, user_message: str, **kwargs) -> str:
    """调用 DeepSeek 并返回文本"""
    resp = client.chat.completions.create(
        model="deepseek-chat",
        max_tokens=kwargs.get("max_tokens", 1024),
        temperature=0.1,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ],
    )
    return resp.choices[0].message.content or ""


# ── 固定系统提示（闲聊兜底）─────────────────────────────────────

GREETING_PROMPT = """你是零件成本管理系统的智能助手。
用户可能与你闲聊（打招呼、问好），此时直接友好回复即可。
如果用户问的是业务数据相关问题，坚持使用 Text-to-SQL 查询数据库来回答。"""


@router.post("/chat")
def chat(request: ChatRequest):
    """Text-to-SQL 智能问答"""
    if not client:
        return ChatResponse(reply="❌ AI 助手未配置（缺少 API Key），请在 .env 中设置 DEEPSEEK_API_KEY 后重启服务。")

    question = request.message.strip()
    if not question:
        return ChatResponse(reply="请输入您的问题。")

    try:
        # ── Step 1: 生成 SQL ──
        sql_raw = call_llm(
            GREETING_PROMPT,
            build_sql_gen_prompt(question),
            max_tokens=512,
        ).strip()

        # 如果是闲聊，直接回复
        if sql_raw.startswith("NO_SQL:"):
            return ChatResponse(reply=sql_raw[7:].strip())

        # 清理 SQL（去掉 markdown 代码块）
        sql = re.sub(r'^```(?:sql)?\s*', '', sql_raw, flags=re.IGNORECASE)
        sql = re.sub(r'\s*```$', '', sql)

        # 安全检查
        if not is_safe_select(sql):
            return ChatResponse(reply="❌ 只能查询数据，不支持数据修改操作。请重新描述您的问题。")

        # ── Step 2: 执行 SQL ──
        try:
            results = execute_sql(sql)
        except RuntimeError as e:
            # SQL 执行失败，重试一次
            retry_prompt = f"""你生成的 SQL 执行出错。请修正后重新输出 SQL。

数据库 Schema：
{DB_SCHEMA}

用户问题：{question}
之前的错误 SQL：{sql}
错误信息：{e}

请输出修正后的 SQL（仅 SELECT）："""
            sql_fixed = call_llm(GREETING_PROMPT, retry_prompt, max_tokens=512).strip()
            sql_fixed = re.sub(r'^```(?:sql)?\s*', '', sql_fixed, flags=re.IGNORECASE)
            sql_fixed = re.sub(r'\s*```$', '', sql_fixed)

            if is_safe_select(sql_fixed):
                results = execute_sql(sql_fixed)
                sql = sql_fixed  # 记录最终使用的 SQL
            else:
                return ChatResponse(reply=f"❌ 查询执行出错，请换个方式描述您的问题。\n> 错误: {e}")

        # ── Step 3: 生成回答 ──
        answer = call_llm(
            "你是一个零件成本管理系统助手，用中文简洁回答用户问题。",
            build_answer_prompt(question, sql, results),
            max_tokens=1024,
        )

        return ChatResponse(reply=answer)

    except Exception as e:
        return ChatResponse(reply=f"❌ 请求失败: {str(e)}")
