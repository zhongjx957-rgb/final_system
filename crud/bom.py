from sqlalchemy.orm import Session

from model import BOM
from schemas import BOMCreate


def list_all(db: Session) -> list[BOM]:
    return db.query(BOM).all()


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
