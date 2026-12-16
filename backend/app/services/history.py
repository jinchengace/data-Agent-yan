from typing import List

from app.repositories.query_history import list_query_history, delete_query_history
from app.schemas.models import QueryHistoryRecord


async def get_query_history(
    limit: int,
) -> list[QueryHistoryRecord]:
    list_result:List[dict]=await list_query_history(limit)
    return [ QueryHistoryRecord(**item) for item in list_result]

async def remove_query_history(history_id: int) -> bool:
    return await delete_query_history(history_id)