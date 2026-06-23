from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from crud import get_db, list_cost_items, get_cost_item, get_cost_item_by_part
from crud import create_cost_item, update_cost_item, delete_cost_item
from crud import calculate_part_cost
from schemas import CostItemBase, CostItemCreate, Response


router = APIRouter(prefix="/cost-items", tags=["成本项目"])


@router.get("/")
def list_all(db: Session = Depends(get_db)):
    data = [CostItemBase.model_validate(o) for o in list_cost_items(db)]
    return Response(data=data)


@router.get("/{obj_id}")
def get(obj_id: int, db: Session = Depends(get_db)):
    obj = get_cost_item(db, obj_id)
    if not obj:
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(data=CostItemBase.model_validate(obj))


@router.get("/by-part/{part_id}")
def get_by_part(part_id: int, db: Session = Depends(get_db)):
    obj = get_cost_item_by_part(db, part_id)
    if not obj:
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到该零件的成本记录", data=None).model_dump(),
        )
    return Response(data=CostItemBase.model_validate(obj))


@router.post("/")
def create(data: CostItemCreate, db: Session = Depends(get_db)):
    obj = create_cost_item(db, data)
    return Response(data=CostItemBase.model_validate(obj))


@router.put("/{obj_id}")
def update(obj_id: int, data: CostItemCreate, db: Session = Depends(get_db)):
    obj = update_cost_item(db, obj_id, data)
    if not obj:
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(message="更新成功", data=CostItemBase.model_validate(obj))


@router.delete("/{obj_id}")
def delete(obj_id: int, db: Session = Depends(get_db)):
    if not delete_cost_item(db, obj_id):
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(data="OK")


@router.post("/calculate/{part_id}")
def calculate(part_id: int, currency_id: int = 1, db: Session = Depends(get_db)):
    """根据 BOM 自动计算零件成本"""
    obj = calculate_part_cost(db, part_id, currency_id)
    return Response(data=CostItemBase.model_validate(obj))
