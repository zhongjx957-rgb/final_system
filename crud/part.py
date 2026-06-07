from sqlalchemy.orm import Session

from model import Part
from schemas import PartCreate


def list_all(db: Session) -> list[Part]:
    return db.query(Part).all()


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
    db.delete(obj)
    db.commit()
    return True