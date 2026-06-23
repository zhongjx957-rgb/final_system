from sqlalchemy import Column, Integer, Numeric, ForeignKey, String, DateTime, func
from sqlalchemy.orm import relationship
from config.db_config import Base


class CostItem(Base):
    __tablename__ = "cost_items"

    id = Column(Integer, primary_key=True, index=True)

    part_id = Column(Integer, ForeignKey("parts.id"), nullable=False)
    currency_id = Column(Integer, ForeignKey("currency.id"), nullable=False)

    material_cost = Column(Numeric(12, 2), nullable=False, default=0)
    manufacturing_cost = Column(Numeric(12, 2), nullable=False, default=0)
    overhead_cost = Column(Numeric(12, 2), nullable=False, default=0)
    total_cost = Column(Numeric(12, 2), nullable=False, default=0)

    calculation_rule = Column(String(255), nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    part = relationship("Part", back_populates="cost_items")
    currency = relationship("Currency")