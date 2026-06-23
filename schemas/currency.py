from datetime import datetime

from pydantic import BaseModel, ConfigDict


class CurrencyBase(BaseModel):
    """币别 - 响应/查询"""
    id: int
    name: str
    code: str
    description: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


class CurrencyCreate(BaseModel):
    """币别 - 新增"""
    name: str
    code: str
    description: str | None = None
