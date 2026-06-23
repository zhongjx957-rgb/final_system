from datetime import datetime

from pydantic import BaseModel, ConfigDict


class CostItemBase(BaseModel):
    """成本项 - 响应/查询"""
    id: int
    part_id: int
    currency_id: int
    material_cost: float = 0.00
    manufacturing_cost: float = 0.00
    overhead_cost: float = 0.00
    total_cost: float = 0.00
    calculation_rule: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


class CostItemCreate(BaseModel):
    """成本项 - 新增"""
    part_id: int
    currency_id: int
    material_cost: float = 0.00
    manufacturing_cost: float = 0.00
    overhead_cost: float = 0.00
    calculation_rule: str | None = None
