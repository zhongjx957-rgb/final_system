"""零件成本管理系统 - FastAPI 入口"""
import sys
from pathlib import Path

# 确保项目根目录在模块搜索路径中
sys.path.insert(0, str(Path(__file__).resolve().parent))

from fastapi import FastAPI
from config.db_config import Base, engine
from router import (
    materialtype_router,
    currency_router,
    region_router,
    unit_router,
    part_router,
    bom_router,
)

app = FastAPI(title="零件成本管理系统", version="1.0.0")

Base.metadata.create_all(bind=engine)

app.include_router(materialtype_router)
app.include_router(currency_router)
app.include_router(region_router)
app.include_router(unit_router)
app.include_router(part_router)
app.include_router(bom_router)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
