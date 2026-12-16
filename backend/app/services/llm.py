from langchain_openai import ChatOpenAI

from app.core.config import settings

_llm:ChatOpenAI=None
def get_llm() -> ChatOpenAI:
    global _llm
    if not _llm:
        _llm = ChatOpenAI(
            model=settings.LLM_MODEL,
            api_key=settings.LLM_API_KEY,
            base_url=settings.LLM_BASE_URL,
            temperature=0,
            timeout=settings.LLM_TIMEOUT_SECONDS,
            max_retries=2,
        )
    return _llm

# 给一个提示词，返回大模型查询结果
async def invoke_text(prompt: str) -> str:
    message = await get_llm().ainvoke(prompt)
    if isinstance(message.content, str):
        return message.content.strip()
    return "".join(
        str(part)
        for part in message.content
    ).strip()