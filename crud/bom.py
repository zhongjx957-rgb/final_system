from sqlalchemy.orm import Session

from model import BOM, Part, CostItem
from schemas import BOMCreate


def list_all(db: Session) -> list[BOM]:
    return db.query(BOM).all()


def get_children_by_parent(db: Session, parent_part_id: int) -> list[dict]:
    """
    返回父零件下所有 BOM 子项，附带子件信息与成本。
    每条记录: {id, child_part_id, child_code, child_name, quantity,
               material_cost, manufacturing_cost, total_cost, subtotal}
    """
    entries = db.query(BOM).filter(BOM.parent_part_id == parent_part_id).all()
    results = []
    for entry in entries:
        child = db.get(Part, entry.child_part_id)
        cost = (
            db.query(CostItem)
            .filter(CostItem.part_id == entry.child_part_id)
            .order_by(CostItem.created_at.desc())
            .first()
        )
        child_total = float(cost.total_cost) if cost else 0.0
        results.append({
            "id": entry.id,
            "child_part_id": entry.child_part_id,
            "child_code": child.code if child else "",
            "child_name": child.name if child else f"零件#{entry.child_part_id}",
            "quantity": float(entry.quantity),
            "material_cost": float(cost.material_cost) if cost else 0.0,
            "manufacturing_cost": float(cost.manufacturing_cost) if cost else 0.0,
            "total_cost": child_total,
            "subtotal": round(child_total * float(entry.quantity), 2),
        })
    return results


def get_by_id(db: Session, obj_id: int) -> BOM | None:
    return db.get(BOM, obj_id)


def create(db: Session, data: BOMCreate) -> BOM:
    obj = BOM(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update(db: Session, obj_id: int, data: BOMCreate) -> BOM | None:
    obj = db.get(BOM, obj_id)
    if not obj:
        return None
    for field, value in data.model_dump().items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj


def delete(db: Session, obj_id: int) -> bool:
    obj = db.get(BOM, obj_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
