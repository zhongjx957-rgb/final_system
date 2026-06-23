# app/models/part.py
from datetime import datetime

from sqlalchemy import Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import mapped_column, relationship

from config.db_config import Base


class Part(Base):
    __tablename__ = "parts"
    """零件表"""

    id = mapped_column(Integer, primary_key=True, index=True)
    code = mapped_column(String(100), unique=True, nullable=False, comment="零件编码")
    name = mapped_column(String(100), nullable=False, comment="零件名称")
    description = mapped_column(Text, nullable=True, comment="零件描述")

    material_type_id = mapped_column(Integer, ForeignKey("material_type.id"), nullable=False)

    created_at = mapped_column(DateTime, default=datetime.now)
    updated_at = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now)

    cost_items = relationship("CostItem", back_populates="part")