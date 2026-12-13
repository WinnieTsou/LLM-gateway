import os

import anthropic

from app.schemas.chat import MessageRequest
from collections.abc import AsyncGenerator

_client: anthropic.AsyncAnthropic | None = None


def _get_client() -> anthropic.AsyncAnthropic:
    global _client
    if _client is None:
        if not os.environ.get("ANTHROPIC_API_KEY"):
            raise anthropic.AnthropicError("ANTHROPIC_API_KEY is not configured")
        _client = anthropic.AsyncAnthropic()
    return _client


async def generate_message(model: str, request: MessageRequest) -> AsyncGenerator[str, None]:
    system = "\n\n".join(m.content for m in request.messages if m.role == "system")
    conversation = [
        {"role": m.role, "content": m.content}
        for m in request.messages
        if m.role != "system"
    ]

    params: dict = {
        "model": model,
        "max_tokens": request.max_tokens,
        "messages": conversation,
    }
    if system:
        params["system"] = system

    async with _get_client().messages.stream(**params) as stream:
        async for text in stream.text_stream:
            yield f"data: {text}\n\n"


async def get_models():
    resp = await _get_client().models.list()
    return [m.id for m in resp.data]
