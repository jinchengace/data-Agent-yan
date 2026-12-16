from openai import AsyncOpenAI
from qdrant_client import AsyncQdrantClient
from redis.asyncio import Redis

from app.core.config import settings

_qdrant: AsyncQdrantClient | None = None
_embedding_client: AsyncOpenAI | None = None

"""
qdrant 就是之前学习的milvus
对Qdrant 以及 Embedding 客户端进行创建，关闭，以及将数据向量化
"""
def get_qdrant() -> AsyncQdrantClient:
    global _qdrant
    if _qdrant is None:
        _qdrant = AsyncQdrantClient(
            url=settings.QDRANT_URL,
            api_key=settings.QDRANT_API_KEY or None,
            check_compatibility=False,
        )
    return _qdrant


def get_embedding_client() -> AsyncOpenAI:
    global _embedding_client
    if _embedding_client is None:
        _embedding_client = AsyncOpenAI(
            api_key=settings.EMBEDDING_API_KEY,
            base_url=settings.EMBEDDING_BASE_URL,
            timeout=30,
        )
    return _embedding_client


async def embed_texts(texts: list[str]) -> list[list[float]]:
    response = await get_embedding_client().embeddings.create(
        model=settings.EMBEDDING_MODEL,
        input=texts,
        dimensions=settings.EMBEDDING_DIM,
    )
    return [item.embedding for item in response.data]

_redis: Redis | None = None
def get_redis() -> Redis:
    global _redis
    if _redis is None:
        _redis = Redis.from_url(
            settings.REDIS_URL,
            decode_responses=True,
        )
    return _redis

async def close_clients() -> None:
    global _qdrant, _embedding_client
    if _qdrant:
        await _qdrant.close()
        _qdrant = None
    if _embedding_client:
        await _embedding_client.close()
        _embedding_client = None
    if _redis:
        await _redis.aclose()
        _redis = None

