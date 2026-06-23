"""零件成本管理系统 - FastAPI 入口"""
import sys
from pathlib import Path

# 确保项目根目录在模块搜索路径中
sys.path.insert(0, str(Path(__file__).resolve().parent))

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from config.db_config import Base, engine
from router import (
    materialtype_router,
    currency_router,
    region_router,
    unit_router,
    part_router,
    bom_router,
    cost_item_router,
    metadata_router,
    llm_router
)

app = FastAPI(title="零件成本管理系统", version="1.0.0")

# CORS — 允许前端跨域访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(materialtype_router)
app.include_router(currency_router)
app.include_router(region_router)
app.include_router(unit_router)
app.include_router(part_router)
app.include_router(bom_router)
app.include_router(cost_item_router)
app.include_router(metadata_router)
app.include_router(llm_router)

# 静态文件 & SPA 入口
STATIC_DIR = Path(__file__).resolve().parent / "static"
STATIC_DIR.mkdir(exist_ok=True)

@app.get("/")
def serve_root():
    """SPA 入口 — 返回 index.html"""
    return FileResponse(STATIC_DIR / "index.html")

# 挂载静态文件目录（支持 JS/CSS/图片等资源）
app.mount("/", StaticFiles(directory=str(STATIC_DIR), html=True), name="static")

