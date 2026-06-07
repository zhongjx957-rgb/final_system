from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from crud import get_db, list_parts, get_part
from crud import create_part, update_part, delete_part
from schemas import PartBase, PartCreate, Response

router = APIRouter(prefix="/parts", tags=["零件"])


@router.get("/")
def list_all(db: Session = Depends(get_db)):
    data = [PartBase.model_validate(o) for o in list_parts(db)]
    return Response(data=data)


@router.get("/{obj_id}")
def get(obj_id: int, db: Session = Depends(get_db)):
    obj = get_part(db, obj_id)
    if not obj:
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(data=PartBase.model_validate(obj))


@router.post("/")
def create(data: PartCreate, db: Session = Depends(get_db)):
    obj = create_part(db, data)
    return Response(data=PartBase.model_validate(obj))


@router.put("/{obj_id}")
def update(obj_id: int, data: PartCreate, db: Session = Depends(get_db)):
    obj = update_part(db, obj_id, data)
    if not obj:
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(message="更新成功", data=PartBase.model_validate(obj))


@router.delete("/{obj_id}")
def delete(obj_id: int, db: Session = Depends(get_db)):
    if not delete_part(db, obj_id):
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(data="OK")