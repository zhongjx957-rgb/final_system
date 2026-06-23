from datetime import datetime

from pydantic import BaseModel, ConfigDict


class BOMBase(BaseModel):
    """物料清单 - 响应/查询"""
    id: int
    parent_part_id: int
    child_part_id: int
    quantity: float = 1.00
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


class BOMCreate(BaseModel):
    """物料清单 - 新增"""
    parent_part_id: int
    child_part_id: int
    quantity: float = 1.00
