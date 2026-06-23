from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from crud import get_db, list_units, get_unit
from crud import create_unit, update_unit, delete_unit
from schemas import UnitBase, UnitCreate, Response

router = APIRouter(prefix="/units", tags=["单位"])


@router.get("/")
def list_all(db: Session = Depends(get_db)):
    data = [UnitBase.model_validate(o) for o in list_units(db)]
    return Response(data=data)


@router.get("/{obj_id}")
def get(obj_id: int, db: Session = Depends(get_db)):
    obj = get_unit(db, obj_id)
    if not obj:
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(data=UnitBase.model_validate(obj))


@router.post("/")
def create(data: UnitCreate, db: Session = Depends(get_db)):
    obj = create_unit(db, data)
    return Response(data=UnitBase.model_validate(obj))


@router.put("/{obj_id}")
def update(obj_id: int, data: UnitCreate, db: Session = Depends(get_db)):
    obj = update_unit(db, obj_id, data)
    if not obj:
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(message="更新成功", data=UnitBase.model_validate(obj))


@router.delete("/{obj_id}")
def delete(obj_id: int, db: Session = Depends(get_db)):
    if not delete_unit(db, obj_id):
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(data="OK")
