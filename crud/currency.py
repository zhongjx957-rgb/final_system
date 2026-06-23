from sqlalchemy.orm import Session

from model import Currency
from schemas import CurrencyCreate


def list_all(db: Session) -> list[Currency]:
    return db.query(Currency).all()


def get_by_id(db: Session, obj_id: int) -> Currency | None:
    return db.get(Currency, obj_id)


def create(db: Session, data: CurrencyCreate) -> Currency:
    obj = Currency(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update(db: Session, obj_id: int, data: CurrencyCreate) -> Currency | None:
    obj = db.get(Currency, obj_id)
    if not obj:
        return None
    for field, value in data.model_dump().items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj


def delete(db: Session, obj_id: int) -> bool:
    obj = db.get(Currency, obj_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
