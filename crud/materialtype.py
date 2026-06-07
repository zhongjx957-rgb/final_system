from sqlalchemy.orm import Session

from model import MaterialType
from schemas import MaterialTypeCreate


def list_all(db: Session) -> list[MaterialType]:
    return db.query(MaterialType).all()


def get_by_id(db: Session, obj_id: int) -> MaterialType | None:
    return db.get(MaterialType, obj_id)


def create(db: Session, data: MaterialTypeCreate) -> MaterialType:
    obj = MaterialType(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update(db: Session, obj_id: int, data: MaterialTypeCreate) -> MaterialType | None:
    obj = db.get(MaterialType, obj_id)
    if not obj:
        return None
    for field, value in data.model_dump().items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj


def delete(db: Session, obj_id: int) -> bool:
    obj = db.get(MaterialType, obj_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
