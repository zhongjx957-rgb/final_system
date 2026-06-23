from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from crud import get_db, list_boms, get_bom
from crud import create_bom, update_bom, delete_bom
from crud import get_children_by_parent
from schemas import BOMBase, BOMCreate, Response


router = APIRouter(prefix="/boms", tags=["物料清单"])


@router.get("/")
def list_all(db: Session = Depends(get_db)):
    data = [BOMBase.model_validate(o) for o in list_boms(db)]
    return Response(data=data)


@router.get("/{obj_id}")
def get(obj_id: int, db: Session = Depends(get_db)):
    obj = get_bom(db, obj_id)
    if not obj:
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(data=BOMBase.model_validate(obj))


@router.get("/by-parent/{parent_part_id}")
def get_by_parent(parent_part_id: int, db: Session = Depends(get_db)):
    """返回父零件下所有 BOM 子项明细，含子件信息与成本"""
    children = get_children_by_parent(db, parent_part_id)
    return Response(data=children)


@router.post("/")
def create(data: BOMCreate, db: Session = Depends(get_db)):
    obj = create_bom(db, data)
    return Response(data=BOMBase.model_validate(obj))


@router.put("/{obj_id}")
def update(obj_id: int, data: BOMCreate, db: Session = Depends(get_db)):
    obj = update_bom(db, obj_id, data)
    if not obj:
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(message="更新成功", data=BOMBase.model_validate(obj))


@router.delete("/{obj_id}")
def delete(obj_id: int, db: Session = Depends(get_db)):
    if not delete_bom(db, obj_id):
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(data="OK")
