from httpx import AsyncClient
from openai import AsyncOpenAI

from bot.core.config import settings

_http_client = AsyncClient(proxy=settings.proxy) if settings.proxy else None

client = AsyncOpenAI(
    http_client=_http_client,
)


async def chat_completion(
    messages: list[dict[str, str]],
    model: str = "gpt-4o-mini",
    temperature: float = 0.7,
) -> str:
    response = await client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
    )
    return response.choices[0].message.content or ""
