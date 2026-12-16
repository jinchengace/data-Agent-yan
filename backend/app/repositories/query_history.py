# 对历史数据进行 新增，查询，删除操作
# pgsql的操作
from app.core.database import get_meta_pool

# 保存一条历史查询消息
async def save_query_history(
    question: str,
    sql: str,
    duration_ms: int,
    chart_type: str,
) :
    pool=await get_meta_pool()
    async with pool.connection() as conn, conn.cursor() as cur:
        await cur.execute(
            "INSERT INTO bi_query_history "
            "(question, sql, duration_ms,chart_type) "
            "VALUES (%s, %s, %s,%s)",
            (question, sql, duration_ms,chart_type),
        )

# 查询所有历史消息
async def list_query_history(limit: int = 100) -> list[dict]:
    pool = await get_meta_pool()
    async with pool.connection() as conn, conn.cursor() as cur:
        await cur.execute(
            "SELECT id, question, sql, duration_ms, created_at,chart_type "
            "FROM bi_query_history "
            "ORDER BY created_at DESC LIMIT %s",
            (limit,),
        )
        return [
            {
                "id": row[0],
                "question": row[1],
                "sql": row[2],
                "duration_ms": row[3],
                "created_at": row[4].isoformat(),
                "chart_type": row[5],
            }
            for row in await cur.fetchall()
        ]

# 删除某一条历史消息
async def delete_query_history(history_id: int) -> bool:
    pool = await get_meta_pool()
    async with pool.connection() as conn, conn.cursor() as cur:
        await cur.execute(
            "DELETE FROM bi_query_history WHERE id = %s",
            (history_id,),
        )
        return cur.rowcount > 0