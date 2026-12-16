from fastapi import APIRouter, Query, HTTPException

from app.schemas.models import QueryHistoryRecord
from app.services.history import get_query_history, remove_query_history

router = APIRouter(tags=["history"],prefix="/history")



@router.get("", response_model=list[QueryHistoryRecord])
async def query(limit: int = Query(default=100, ge=1, le=200),) -> list[QueryHistoryRecord]:
    return await get_query_history(limit)

@router.delete("/{history_id}")
async def history_delete(history_id: int):
    if not await remove_query_history(history_id):
        raise HTTPException(
            status_code=404,
            detail="查询记录不存在",
        )