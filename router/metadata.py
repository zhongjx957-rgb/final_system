import json
from pathlib import Path
from fastapi import APIRouter

router = APIRouter(prefix="/metadata", tags=["元数据管理"])


@router.get("/data-dictionary")
def get_data_dictionary():
    file_path = Path("metadata/data_dictionary.json")

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    return data