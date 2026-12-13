from app.schemas.chat import MessageRequest
from app.services import claude
from collections.abc import AsyncGenerator


async def generate_message(model: str, request: MessageRequest) -> AsyncGenerator[str, None]:
    async for chunk in claude.generate_message(model, request):
        yield chunk


async def get_model_list() -> list[str]:
    return await claude.get_models()

