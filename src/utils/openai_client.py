import httpx

from openai import AsyncOpenAI

from src.config import cfg


http_client = httpx.AsyncClient(proxy=cfg.PROXY) if cfg.USE_PROXY else None
client = AsyncOpenAI(api_key=cfg.OPENAI_API_KEY, http_client=http_client)


async def ask(messages: list[dict]) -> str:
    response = await client.chat.completions.create(
        model=cfg.OPENAI_MODEL,
        messages=messages,
    )
    return response.choices[0].message.content or ""
