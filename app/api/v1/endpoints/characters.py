from typing import Annotated, Any, Dict

from fastapi import APIRouter, HTTPException, Path, Query

router = APIRouter(tags=["characters"])


@router.get("/all/")
async def get_characters() -> Dict[str, Any]:
    return {"characters": "empty"}
