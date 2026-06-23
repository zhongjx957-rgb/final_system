from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from crud import get_db, list_regions, get_region
from crud import create_region, update_region, delete_region
from schemas import RegionBase, RegionCreate, Response

router = APIRouter(prefix="/regions", tags=["地区"])


@router.get("/")
def list_all(db: Session = Depends(get_db)):
    data = [RegionBase.model_validate(o) for o in list_regions(db)]
    return Response(data=data)


@router.get("/{obj_id}")
def get(obj_id: int, db: Session = Depends(get_db)):
    obj = get_region(db, obj_id)
    if not obj:
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(data=RegionBase.model_validate(obj))


@router.post("/")
def create(data: RegionCreate, db: Session = Depends(get_db)):
    obj = create_region(db, data)
    return Response(data=RegionBase.model_validate(obj))


@router.put("/{obj_id}")
def update(obj_id: int, data: RegionCreate, db: Session = Depends(get_db)):
    obj = update_region(db, obj_id, data)
    if not obj:
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(message="更新成功", data=RegionBase.model_validate(obj))


@router.delete("/{obj_id}")
def delete(obj_id: int, db: Session = Depends(get_db)):
    if not delete_region(db, obj_id):
        return JSONResponse(
            status_code=404,
            content=Response(code=404, message="未找到", data=None).model_dump(),
        )
    return Response(data="OK")
