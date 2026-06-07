from datetime import datetime

from pydantic import BaseModel, ConfigDict


class PartBase(BaseModel):
    """零件 - 响应/查询"""
    id: int
    code: str
    name: str
    description: str | None = None
    material_type_id: int
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


class PartCreate(BaseModel):
    """零件 - 新增"""
    code: str
    name: str
    description: str | None = None
    material_type_id: int