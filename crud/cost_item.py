from sqlalchemy.orm import Session

from model import CostItem, Part, BOM
from schemas import CostItemCreate


# ── 预设规则常量 ──────────────────────────────────────────────

MANUFACTURING_RATE = 0.20   # 单个零件制造成本 = 材料成本 × 20%
OVERHEAD_RATE = 0.10        # 间接成本 = (材料 + 制造) × 10%


# ── 基础 CRUD ─────────────────────────────────────────────────

def list_all(db: Session) -> list[CostItem]:
    return db.query(CostItem).all()


def get_by_id(db: Session, obj_id: int) -> CostItem | None:
    return db.get(CostItem, obj_id)


def get_by_part(db: Session, part_id: int) -> CostItem | None:
    """获取某零件最新的成本记录"""
    return (
        db.query(CostItem)
        .filter(CostItem.part_id == part_id)
        .order_by(CostItem.created_at.desc())
        .first()
    )


def create(db: Session, data: CostItemCreate) -> CostItem:
    d = data.model_dump()
    d["total_cost"] = round(d["material_cost"] + d["manufacturing_cost"] + d["overhead_cost"], 2)
    obj = CostItem(**d)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update(db: Session, obj_id: int, data: CostItemCreate) -> CostItem | None:
    obj = db.get(CostItem, obj_id)
    if not obj:
        return None
    d = data.model_dump()
    d["total_cost"] = round(d["material_cost"] + d["manufacturing_cost"] + d["overhead_cost"], 2)
    for field, value in d.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj


def delete(db: Session, obj_id: int) -> bool:
    obj = db.get(CostItem, obj_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True


# ── 成本计算 ──────────────────────────────────────────────────

def calculate_part_cost(
    db: Session,
    part_id: int,
    currency_id: int,
    _visited: set | None = None,
) -> CostItem:
    """
    递归计算零件成本，存入 CostItem。

    规则：
      ─ 单个零件（无 BOM 子项）─────────────────────────
        material_cost     = 已有 CostItem.material_cost（用户录入），否则 0
        manufacturing_cost = material_cost × 20%（自动）
        overhead_cost      = (material + mfg) × 10%（自动）
        total_cost         = 三者求和

      ─ 组装零件（有 BOM 子项）─────────────────────────
        material_cost     = Σ(子件 total_cost × 用量)  递归计算
        manufacturing_cost = 已有 CostItem.manufacturing_cost（用户录入组装费），否则 0
        overhead_cost      = 0（组装件不计间接费用）
        total_cost         = material + mfg（子件已含自身间接费）
    """
    if _visited is None:
        _visited = set()

    # 循环引用检测
    if part_id in _visited:
        existing = get_by_part(db, part_id)
        return existing
    _visited.add(part_id)

    bom_entries = db.query(BOM).filter(BOM.parent_part_id == part_id).all()
    existing = get_by_part(db, part_id)

    if bom_entries:
        # ── 组装零件：材料成本从子件递归 ──
        material_cost = 0.0
        for entry in bom_entries:
            child_cost = get_by_part(db, entry.child_part_id)
            if not child_cost:
                child_cost = calculate_part_cost(db, entry.child_part_id, currency_id, _visited)
            child_total = float(child_cost.total_cost) if child_cost else 0.0
            material_cost += child_total * float(entry.quantity)
        material_cost = round(material_cost, 2)
        # 组装费：用户录入的 manufacturing_cost
        mfg = float(existing.manufacturing_cost) if existing else 0.0
    else:
        # ── 单个零件：材料成本从已有记录读取 ──
        material_cost = float(existing.material_cost) if existing else 0.0
        # 单个零件制造成本 = 材料 × 20%（自动）
        mfg = round(material_cost * MANUFACTURING_RATE, 2)

    if bom_entries:
        # ── 组装零件：组装件不计间接费用 ──
        overhead = 0.0
        mfg_label = f"组装费={mfg}"
    else:
        # ── 单个零件 ──
        overhead = round((material_cost + mfg) * OVERHEAD_RATE, 2)
        mfg_label = f"制造={mfg}({MANUFACTURING_RATE*100}%)"
    if bom_entries:
        rule_str = f"材料={material_cost}, {mfg_label}"
    else:
        rule_str = (
            f"材料={material_cost}, "
            f"{mfg_label}, "
            f"间接={overhead}({OVERHEAD_RATE*100}%)"
        )

    if existing:
        # 更新已有记录
        existing.material_cost = material_cost
        existing.manufacturing_cost = mfg
        existing.overhead_cost = overhead
        existing.total_cost = round(material_cost + mfg + overhead, 2)
        existing.calculation_rule = rule_str
        db.commit()
        db.refresh(existing)
        return existing
    else:
        return create(db, CostItemCreate(
            part_id=part_id,
            currency_id=currency_id,
            material_cost=material_cost,
            manufacturing_cost=mfg,
            overhead_cost=overhead,
            calculation_rule=rule_str,
        ))

