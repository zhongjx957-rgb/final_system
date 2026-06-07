from sqlalchemy.orm import Session

from model import Region
from schemas import RegionCreate


def list_all(db: Session) -> list[Region]:
    return db.query(Region).all()


def get_by_id(db: Session, obj_id: int) -> Region | None:
    return db.get(Region, obj_id)


def create(db: Session, data: RegionCreate) -> Region:
    obj = Region(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update(db: Session, obj_id: int, data: RegionCreate) -> Region | None:
    obj = db.get(Region, obj_id)
    if not obj:
        return None
    for field, value in data.model_dump().items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj


def delete(db: Session, obj_id: int) -> bool:
    obj = db.get(Region, obj_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
