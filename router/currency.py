from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from crud import get_db, list_currencies, get_currency
from crud import create_currency, update_currency, delete_currency
from schemas import CurrencyBase, CurrencyCreate, Response

router = APIRouter(prefix="/currencies", tags=["币别"])


@router.get("/")
def list_all(db: Session = Depends(get_db)):
    data = [CurrencyBase.model_validate(o) for o in list_currencies(db)]
    return Response(data=data)


@router.get("/{obj_id}")
def get(obj_id: int, db: Session = Depends(get_db)):
    obj = get_currency(db, obj_id)
    if not obj:
        return JSONResponse(
            status_code=404,  
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(data=CurrencyBase.model_validate(obj))


@router.post("/")
def create(data: CurrencyCreate, db: Session = Depends(get_db)):
    obj = create_currency(db, data)
    return Response(data=CurrencyBase.model_validate(obj))


@router.put("/{obj_id}")
def update(obj_id: int, data: CurrencyCreate, db: Session = Depends(get_db)):
    obj = update_currency(db, obj_id, data)
    if not obj:
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(message="更新成功", data=CurrencyBase.model_validate(obj))


@router.delete("/{obj_id}")
def delete(obj_id: int, db: Session = Depends(get_db)):
    if not delete_currency(db, obj_id):
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(data="OK")
