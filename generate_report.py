"""生成工业数据管理与应用课程设计报告"""
from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

doc = Document()

# ── 页面设置 ─────────────────────────────────────────────────
section = doc.sections[0]
section.page_width = Cm(21)
section.page_height = Cm(29.7)
section.top_margin = Cm(2.54)
section.bottom_margin = Cm(2.54)
section.left_margin = Cm(3.17)
section.right_margin = Cm(3.17)

# ── 默认样式 ─────────────────────────────────────────────────
style = doc.styles['Normal']
style.font.name = '宋体'
style.font.size = Pt(12)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
pf = style.paragraph_format
pf.line_spacing = 1.5
pf.space_before = Pt(0)
pf.space_after = Pt(0)

def set_heading_font(heading, size=16, bold=True):
    """设置标题字体"""
    heading.font.name = '黑体'
    heading.font.size = Pt(size)
    heading.font.bold = bold
    heading.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

def add_heading_custom(text, level=1):
    """添加自定义标题"""
    sizes = {0: 22, 1: 16, 2: 14, 3: 12}
    sz = sizes.get(level, 12)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT if level > 0 else WD_ALIGN_PARAGRAPH.CENTER
    if level == 0:
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(12)
    else:
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.font.name = '黑体'
    run.font.size = Pt(sz)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    return p

def add_body(text):
    """添加正文段落（首行缩进2字符）"""
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0.74)
    p.paragraph_format.line_spacing = 1.5
    run = p.add_run(text)
    run.font.name = '宋体'
    run.font.size = Pt(12)
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    return p

def add_code_block(code_text):
    """添加代码块"""
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1)
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.0
    run = p.add_run(code_text)
    run.font.name = 'Courier New'
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(50, 50, 50)
    return p

def add_bullet(text, level=0):
    """添加带圆点的列表项"""
    p = doc.add_paragraph(style='List Bullet')
    p.clear()
    p.paragraph_format.left_indent = Cm(0.74 + level * 0.5)
    p.paragraph_format.line_spacing = 1.5
    run = p.add_run(text)
    run.font.name = '宋体'
    run.font.size = Pt(12)
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    return p

def add_table_row(table, cells_data, bold=False):
    """添加表格行"""
    row = table.add_row()
    for i, text in enumerate(cells_data):
        cell = row.cells[i]
        cell.text = ''
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(str(text))
        run.font.name = '宋体'
        run.font.size = Pt(10)
        run.font.bold = bold
        run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')

# ═══════════════════════════════════════════════════════════════
# 封面
# ═══════════════════════════════════════════════════════════════
for _ in range(6):
    doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('工业数据管理与应用')
run.font.name = '黑体'
run.font.size = Pt(28)
run.font.bold = True
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('课程设计报告')
run.font.name = '黑体'
run.font.size = Pt(28)
run.font.bold = True
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

doc.add_paragraph()
doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('零件成本管理系统')
run.font.name = '黑体'
run.font.size = Pt(22)
run.font.bold = True
run.font.color.rgb = RGBColor(184, 117, 62)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

for _ in range(4):
    doc.add_paragraph()

info_items = [
    ('姓    名：', '[填写]'),
    ('学    号：', '[填写]'),
    ('班    级：', '[填写]'),
    ('提交日期：', '2026年6月'),
]
for label, value in info_items:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f'{label}{value}')
    run.font.name = '宋体'
    run.font.size = Pt(14)
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')

# ── 分页 ──
doc.add_page_break()

# ═══════════════════════════════════════════════════════════════
# 目录页
# ═══════════════════════════════════════════════════════════════
add_heading_custom('目  录', 0)
toc_items = [
    ('一、设计背景与目标', 3),
    ('二、核心设计原则', 3),
    ('三、系统架构', 4),
    ('四、功能实现', 5),
    ('    4.1 基础配置数据管理', 5),
    ('    4.2 零件主数据管理', 5),
    ('    4.3 BOM管理', 6),
    ('    4.4 零件成本计算与分析', 6),
    ('    4.5 元数据与数据地图', 7),
    ('    4.6 AI智能助手', 7),
    ('五、关键代码展示', 8),
    ('六、系统运行展示', 9),
    ('七、总结与展望', 10),
    ('参考文献', 10),
]
for title, page in toc_items:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.8
    p.paragraph_format.tab_stops.add_tab_stop(Cm(14), alignment=WD_ALIGN_PARAGRAPH.RIGHT, leader=1)
    run = p.add_run(title)
    run.font.name = '宋体'
    run.font.size = Pt(12)
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run = p.add_run(f'\t{page}')
    run.font.name = '宋体'
    run.font.size = Pt(12)
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')

doc.add_page_break()

# ═══════════════════════════════════════════════════════════════
# 一、设计背景与目标
# ═══════════════════════════════════════════════════════════════
add_heading_custom('一、设计背景与目标')

add_body('在工业4.0和智能制造的背景下，企业对数据的治理能力已成为核心竞争力。零件成本管理作为制造业'
         '核心业务环节，涉及零件主数据管理、物料清单（BOM）管理、成本核算等多个数据域。传统的手工'
         '管理方式存在数据不一致、计算效率低、难以追溯等问题，亟需一套系统化的数据管理平台。')

add_body('本课程设计旨在使用Python技术栈，构建一个结构清晰、数据可信、易于扩展的零件成本管理系统'
         '原型。系统采用FastAPI作为后端框架，结合MySQL数据库和SQLAlchemy ORM技术，实现高效的'
         '数据持久化与查询。前端采用现代化单页应用（SPA）架构，提供直观友好的用户交互体验。')

add_body('在设计过程中，特别注重数据治理理念的融入：通过明确业务对象的数据管理责任、建立统一的'
         '数据标准、确保数据同源和元数据驱动，使系统不仅实现基本的数据管理和计算功能，更体现数据'
         '作为核心资产进行管理的思想。同时，系统集成基于大语言模型（LLM）的AI助手，为用户提供'
         '智能化的使用指导和数据分析支持。')

# ═══════════════════════════════════════════════════════════════
# 二、核心设计原则
# ═══════════════════════════════════════════════════════════════
add_heading_custom('二、核心设计原则')

add_body('本系统在实现过程中严格遵循以下数据治理核心原则：')

add_heading_custom('2.1 业务负责制', 2)
add_body('通过清晰的模块划分和代码注释，明确"零件"、"成本项"等核心数据的管理责任。'
         'model层定义数据结构，crud层封装数据操作，router层暴露API接口，各层职责分明，'
         '便于团队协作和后期维护。')

add_heading_custom('2.2 统一语言', 2)
add_body('建立并遵循一套内部的数据标准和信息架构。系统中统一的配置数据（Currency货币、'
         'Unit单位、Region地区、MaterialType物料类型）作为"统一语言"，被所有业务模块通过'
         '外键关联引用，禁止硬编码，确保数据定义清晰、无歧义。')

add_heading_custom('2.3 数据同源', 2)
add_body('确保关键数据有且仅有一个权威来源。零件信息是系统核心业务对象，所有关于该零件的'
         '信息（BOM组成、成本数据）都通过外键关联到parts表的主键ID，避免数据冗余和不一致。')

add_heading_custom('2.4 元数据驱动', 2)
add_body('系统具备基本的元数据管理能力。通过JSON格式的数据字典，完整描述核心数据表的字段'
         '名称、数据类型、主外键关系等元信息，并在用户界面提供"数据字典"查看入口，帮助用户'
         '理解数据的含义、来源和结构。')

# ═══════════════════════════════════════════════════════════════
# 三、系统架构
# ═══════════════════════════════════════════════════════════════
add_heading_custom('三、系统架构')

add_body('本系统采用前后端分离的架构设计，整体技术栈如下：')

# 技术栈表
table = doc.add_table(rows=1, cols=2)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.style = 'Table Grid'
# Header
hdr = table.rows[0]
for i, text in enumerate(['层次', '技术选型']):
    cell = hdr.cells[i]
    cell.text = ''
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = '黑体'
    run.font.size = Pt(11)
    run.font.bold = True
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

tech_stack = [
    ('后端框架', 'FastAPI (Python 3.12)'),
    ('ORM框架', 'SQLAlchemy 2.0'),
    ('数据库', 'MySQL 8.0 (PyMySQL驱动)'),
    ('数据验证', 'Pydantic v2'),
    ('前端技术', 'Vanilla JS SPA + Plotly.js'),
    ('AI助手', 'Anthropic Claude API'),
    ('开发工具', 'Claude Code (大语言模型辅助编程)'),
]
for layer, tech in tech_stack:
    add_table_row(table, [layer, tech])

doc.add_paragraph()

add_body('系统采用分层架构：')
add_body('（1）Model层：使用SQLAlchemy ORM定义数据模型，映射到MySQL数据库表；')
add_body('（2）CRUD层：封装数据库操作逻辑，提供统一的数据访问接口；')
add_body('（3）Router层：基于FastAPI的API路由，对外提供RESTful接口；')
add_body('（4）Schema层：使用Pydantic定义请求/响应的数据格式；')
add_body('（5）前端层：单页应用（SPA）通过Fetch API与后端通信，实现完整的CRUD和数据分析功能。')

add_body('前后端通过JSON格式进行数据交换，API采用统一的响应格式：{code, message, data}。'
         '系统使用CORS中间件允许跨域访问，便于前后端分离部署。')

doc.add_page_break()

# ═══════════════════════════════════════════════════════════════
# 四、功能实现
# ═══════════════════════════════════════════════════════════════
add_heading_custom('四、功能实现')

add_heading_custom('4.1 基础配置数据管理', 2)
add_body('基础配置数据包括Currency（币别）、Unit（单位）、Region（地区）、MaterialType'
         '（物料类型）四个维度。这些数据是系统的"统一语言"，为业务运行提供标准化的参考数据。')

add_body('每个配置数据模型均包含id主键、name名称、code编码（唯一标识）、description描述'
         '以及created_at/updated_at时间戳字段。前端提供了统一的管理页面，支持对配置数据'
         '进行增、删、改、查（CRUD）操作。所有引用这些配置数据的地方（如零件的成本货币）'
         '都通过外键关联，确保数据的完整性和一致性。')

add_heading_custom('4.2 零件主数据管理', 2)
add_body('零件（Part）是系统的核心业务对象。零件模型包含零件编码code（唯一标识）、名称name、'
         '描述description以及物料类型material_type_id（外键关联MaterialType）。')

add_body('系统实现了零件数据的完整CRUD功能，并提供零件列表页面。列表展示了零件的编码、名称、'
         '物料类型、类型标识（单个/组装件）、材料成本和总成本。对于有BOM子项的组装零件，'
         '提供"查看BOM"快捷按钮，可直接跳转到BOM详情页查看其组成结构，体现了"数据联接"的思想。')

add_heading_custom('4.3 BOM管理', 2)
add_body('物料清单（BOM）记录了父零件与子零件之间的组成关系，包括用量（quantity）信息。'
         'BOM数据是典型的事务数据，它通过引用Part主数据来建立零件间的层级关系。')

add_body('BOM管理页面提供BOM关系的增删改查功能。在成本项目管理页面，用户可以通过"查看详情"'
         '进入组装件的详细视图，查看其子零件构成、用量、单价和小计等完整的BOM组成明细。'
         '系统支持递归成本计算，能够自底向上逐层汇总组装件的总成本。')

add_heading_custom('4.4 零件成本计算与分析', 2)
add_body('成本项（CostItem）模型用于记录单个零件的成本构成，包括：材料成本（material_cost）、'
         '制造成本（manufacturing_cost）、间接费用（overhead_cost）和总成本（total_cost）。'
         '成本项通过part_id关联零件，通过currency_id关联币别。')

add_body('成本计算规则设计如下：')
add_body('（1）单个零件：材料成本由用户录入，制造成本自动按材料成本的20%计算，间接费用按'
         '（材料成本+制造成本）×10%计算，总成本为三者之和。')
add_body('（2）组装零件：材料成本为所有子零件成本（递归计算）乘以用量之和，制造成本为用户'
         '录入的组装费，组装件不计间接费用，总成本为材料成本与制造成本之和。')

add_body('在成本详情页面，系统利用Plotly.js动态生成饼图，直观展示材料成本、制造成本和间接费用'
         '的占比分布，支持业务决策分析。这体现了"报告数据"的价值，其计算逻辑和数据来源清晰、可追溯。')

add_heading_custom('4.5 元数据与数据地图', 2)
add_body('系统创建了完整的元数据字典（data_dictionary.json），覆盖material_type、currency、'
         'region、unit、parts、bom、cost_items共7张核心数据表。每张表包含表名、表描述、'
         '字段名称、字段描述、数据类型、主键/外键标识等完整元信息。')

add_body('在用户界面中，"数据字典"页面以卡片形式展示每张数据表的元信息，包括字段约束标识'
         '（PRIMARY KEY、FOREIGN KEY）和关联关系，类似华为"数据地图"的核心价值，'
         '帮助用户"找得到、读得懂"系统数据。')

add_heading_custom('4.6 AI智能助手（进阶功能）', 2)
add_body('系统集成了基于Anthropic Claude API的AI智能助手。助手了解系统完整的数据库结构、'
         '成本计算规则和功能操作流程，能够回答用户关于系统使用、数据查询和成本分析等方面的问题。')

add_body('AI助手通过浮动聊天按钮激活，采用对话式交互界面。系统自动将数据字典和业务规则构建'
         '为助手的系统上下文，使回答更加精准和上下文相关。这一功能展示了LLM在数据管理系统中'
         '的应用潜力，为用户提供了更加智能化的使用体验。')

doc.add_page_break()

# ═══════════════════════════════════════════════════════════════
# 五、关键代码展示
# ═══════════════════════════════════════════════════════════════
add_heading_custom('五、关键代码展示')

add_heading_custom('5.1 成本计算核心函数', 2)
add_body('以下是零件成本递归计算的核心代码，展示了单个零件和组装零件的差异化计算逻辑：')

code1 = '''def calculate_part_cost(db, part_id, currency_id, _visited=None):
    """递归计算零件成本"""
    if _visited is None:
        _visited = set()
    if part_id in _visited:  # 循环引用检测
        return get_by_part(db, part_id)
    _visited.add(part_id)

    bom_entries = db.query(BOM).filter(
        BOM.parent_part_id == part_id).all()
    existing = get_by_part(db, part_id)

    if bom_entries:  # 组装零件
        material_cost = 0.0
        for entry in bom_entries:
            child_cost = get_by_part(db, entry.child_part_id)
            if not child_cost:
                child_cost = calculate_part_cost(
                    db, entry.child_part_id,
                    currency_id, _visited)
            material_cost += child_cost.total_cost * entry.quantity
        mfg = existing.manufacturing_cost if existing else 0.0
        overhead = 0.0
    else:  # 单个零件
        material_cost = existing.material_cost if existing else 0.0
        mfg = material_cost * 0.20
        overhead = (material_cost + mfg) * 0.10

    # 保存计算结果到CostItem并返回
    ...'''
add_code_block(code1)

add_heading_custom('5.2 零件模型定义', 2)
add_body('以下是Part（零件）数据模型的定义：')

code2 = '''class Part(Base):
    __tablename__ = "parts"
    id = mapped_column(Integer, primary_key=True, index=True)
    code = mapped_column(String(100), unique=True, nullable=False,
                         comment="零件编码")
    name = mapped_column(String(100), nullable=False,
                         comment="零件名称")
    description = mapped_column(Text, nullable=True,
                                comment="零件描述")
    material_type_id = mapped_column(
        Integer, ForeignKey("material_type.id"), nullable=False)
    created_at = mapped_column(DateTime, default=datetime.now)
    updated_at = mapped_column(DateTime, default=datetime.now,
                               onupdate=datetime.now)
    cost_items = relationship("CostItem", back_populates="part")'''
add_code_block(code2)

add_heading_custom('5.3 成本项模型定义', 2)
add_body('以下是CostItem（成本项）数据模型的定义：')

code3 = '''class CostItem(Base):
    __tablename__ = "cost_items"
    id = Column(Integer, primary_key=True, index=True)
    part_id = Column(Integer, ForeignKey("parts.id"), nullable=False)
    currency_id = Column(Integer, ForeignKey("currency.id"),
                         nullable=False)
    material_cost = Column(Numeric(12,2), nullable=False, default=0)
    manufacturing_cost = Column(Numeric(12,2), nullable=False, default=0)
    overhead_cost = Column(Numeric(12,2), nullable=False, default=0)
    total_cost = Column(Numeric(12,2), nullable=False, default=0)
    calculation_rule = Column(String(255), nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(),
                        onupdate=func.now())'''
add_code_block(code3)

# ═══════════════════════════════════════════════════════════════
# 六、系统运行展示
# ═══════════════════════════════════════════════════════════════
add_heading_custom('六、系统运行展示')

add_body('系统启动后，用户通过浏览器访问前端界面。整体界面采用深色侧边栏加浅色主内容的经典'
         '布局，侧边栏包含系统功能导航菜单，包括概览、零件管理、物料清单、成本项目等核心功能'
         '入口，以及物料类型、币别管理、地区管理、单位管理等基础配置管理入口。')

add_body('概览页面以统计卡片形式展示系统核心数据的数量概览（零件总数、物料清单条目、成本记录数'
         '等），并提供快速操作按钮。零件管理页面以表格形式展示所有零件，支持搜索筛选、新增编辑'
         '和删除操作，并为单个零件提供"计算成本"一键功能，为组装零件提供"查看BOM"跳转。')

add_body('成本项目页面是系统的核心分析页面，分为组装件列表和详情视图。在详情视图中，用户可以'
         '查看该零件的成本构成（材料成本、制造成本、间接费用、总成本），通过Plotly饼图直观'
         '分析成本分布结构，同时查看BOM组成明细表，包括子零件编码、名称、用量、单价和小计。')

add_body('AI助手通过浮动按钮激活，以对话框形式提供智能问答服务，回答内容基于系统完整的上下文信息，'
         '为用户提供使用指导和数据解释。')

doc.add_page_break()

# ═══════════════════════════════════════════════════════════════
# 七、总结与展望
# ═══════════════════════════════════════════════════════════════
add_heading_custom('七、总结与展望')

add_body('本课程设计通过构建零件成本管理系统，深入实践了工业数据管理的核心理论和方法。系统完整'
         '实现了基础配置数据管理、零件主数据管理、BOM管理、成本计算与分析、元数据管理五大功能'
         '模块，并在此基础上集成了AI智能助手这一进阶功能。')

add_body('在开发过程中，借助大语言模型（Claude Code）辅助编程，显著提升了开发效率。通过实际'
         '项目开发，深入理解了业务负责制、统一语言、数据同源和元数据驱动等数据治理原则在系统中'
         '的具体应用。')

add_body('未来可以从以下方向进一步优化和完善系统：')
add_body('（1）增加零件生命周期状态管理，完善主数据全生命周期治理；')
add_body('（2）引入数据质量监控机制，实现数据质量的可视化度量；')
add_body('（3）增加数据血缘追踪功能，建立完整的数据链路；')
add_body('（4）扩展AI助手能力，支持自然语言查询和智能成本分析建议；')
add_body('（5）增加用户权限管理和操作审计日志，提升系统安全性。')

# ═══════════════════════════════════════════════════════════════
# 参考文献
# ═══════════════════════════════════════════════════════════════
add_heading_custom('参考文献')

refs = [
    '[1] 华为数据管理部. 华为数据治理之旅[M]. 北京: 机械工业出版社, 2020.',
    '[2] Sebastian Ramirez. FastAPI: Web框架的现代化实践[EB/OL]. https://fastapi.tiangolo.com/, 2023.',
    '[3] SQLAlchemy Authors. SQLAlchemy: The Python SQL Toolkit and ORM[EB/OL]. https://www.sqlalchemy.org/, 2024.',
    '[4] Plotly Technologies Inc. Plotly.js: Open-Source JavaScript Charting Library[EB/OL]. https://plotly.com/javascript/, 2025.',
    '[5] Anthropic. Claude API Documentation[EB/OL]. https://docs.anthropic.com/, 2026.',
    '[6] DAMA International. DAMA数据管理知识体系指南[M]. 北京: 清华大学出版社, 2021.',
]
for ref in refs:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.first_line_indent = Cm(0)
    run = p.add_run(ref)
    run.font.name = '宋体'
    run.font.size = Pt(11)
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')

# ── 保存 ───────────────────────────────────────────────────
output_path = '/Users/vincent/final_system/课程设计报告.docx'
doc.save(output_path)
print(f'报告已生成: {output_path}')
