from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from crud import get_db, list_parts, list_parent_parts
from crud import get_part, create_part, update_part, delete_part
from schemas import PartBase, PartCreate, Response

router = APIRouter(prefix="/parts", tags=["零件"])


@router.get("/")
def list_all(db: Session = Depends(get_db)):
    data = [PartBase.model_validate(o) for o in list_parts(db)]
    return Response(data=data)


@router.get("/parents")
def list_parents(db: Session = Depends(get_db)):
    """只返回有 BOM 子项的零件（组装零件）"""
    data = [PartBase.model_validate(o) for o in list_parent_parts(db)]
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
    try:
        if not delete_part(db, obj_id):
            return JSONResponse(
                status_code=404,
                content=Response(code=404, message="未找到", data=None).model_dump(),
            )
        return Response(data="OK")
    except SQLAlchemyError as e:
        return JSONResponse(
            status_code=500,
            content=Response(
                code=500, message=f"删除失败: {str(e)}", data=None
            ).model_dump(),
        )