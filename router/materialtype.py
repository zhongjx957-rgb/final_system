from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from crud import get_db, list_material_types, get_material_type
from crud import create_material_type, update_material_type, delete_material_type
from schemas import MaterialTypeBase, MaterialTypeCreate, Response

router = APIRouter(prefix="/material-types", tags=["物料类型"])


@router.get("/")
def list_all(db: Session = Depends(get_db)):
    data = [MaterialTypeBase.model_validate(o) for o in list_material_types(db)]
    return Response(data=data)


@router.get("/{obj_id}")
def get(obj_id: int, db: Session = Depends(get_db)):
    obj = get_material_type(db, obj_id)
    if not obj:
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(data=MaterialTypeBase.model_validate(obj))


@router.post("/")
def create(data: MaterialTypeCreate, db: Session = Depends(get_db)):
    obj = create_material_type(db, data)
    return Response(data=MaterialTypeBase.model_validate(obj))


@router.put("/{obj_id}")
def update(obj_id: int, data: MaterialTypeCreate, db: Session = Depends(get_db)):
    obj = update_material_type(db, obj_id, data)
    if not obj:
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(message="更新成功", data=MaterialTypeBase.model_validate(obj))


@router.delete("/{obj_id}")
def delete(obj_id: int, db: Session = Depends(get_db)):
    if not delete_material_type(db, obj_id):
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(data="OK")
