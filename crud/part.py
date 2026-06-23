from sqlalchemy.orm import Session

from model import Part, BOM, CostItem
from schemas import PartCreate


def list_all(db: Session) -> list[Part]:
    return db.query(Part).all()


def list_parents(db: Session) -> list[Part]:
    """返回所有有 BOM 子项的零件（组装零件）"""
    parent_ids = [
        r[0] for r in db.query(BOM.parent_part_id).distinct().all()
    ]
    if not parent_ids:
        return []
    return db.query(Part).filter(Part.id.in_(parent_ids)).all()


def get_by_id(db: Session, obj_id: int) -> Part | None:
    return db.get(Part, obj_id)


def create(db: Session, data: PartCreate) -> Part:
    obj = Part(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update(db: Session, obj_id: int, data: PartCreate) -> Part | None:
    obj = db.get(Part, obj_id)
    if not obj:
        return None
    for field, value in data.model_dump().items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj


def delete(db: Session, obj_id: int) -> bool:
    obj = db.get(Part, obj_id)
    if not obj:
        return False
    # 先删除关联数据（外键约束）
    db.query(BOM).filter(
        (BOM.parent_part_id == obj_id) | (BOM.child_part_id == obj_id)
    ).delete(synchronize_session=False)
    db.query(CostItem).filter(CostItem.part_id == obj_id).delete(synchronize_session=False)
    db.delete(obj)
    db.commit()
    return True