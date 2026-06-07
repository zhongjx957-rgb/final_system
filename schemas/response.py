from typing import Any

from pydantic import BaseModel


class Response(BaseModel):
    """统一 API 响应格式"""
    code: int = 200
    message: str = "操作成功"
    data: Any = None
