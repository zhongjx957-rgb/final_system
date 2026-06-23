from datetime import datetime

from sqlalchemy import Integer, Numeric, DateTime, ForeignKey
from sqlalchemy.orm import mapped_column

from config.db_config import Base


class BOM(Base):
    """物料清单 (Bill of Materials)"""

    __tablename__ = "bom"

    id = mapped_column(Integer, primary_key=True, index=True)
    parent_part_id = mapped_column(Integer, ForeignKey("parts.id"), nullable=False, comment="父零件")
    child_part_id = mapped_column(Integer, ForeignKey("parts.id"), nullable=False, comment="子零件")
    quantity = mapped_column(Numeric(10, 2), default=1.00, comment="用量")

    created_at = mapped_column(DateTime, default=datetime.now)
    updated_at = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now)
