from anthropic import AnthropicError, APIConnectionError, APIStatusError
from fastapi import APIRouter, HTTPException

from app.schemas.chat import MessageRequest
from app.services import chat as chat_service
from fastapi.responses import StreamingResponse

router = APIRouter(tags=["chat"])


@router.post("/{model}/message")
async def create_message(model: str, request: MessageRequest):
    try:
        return StreamingResponse(
            chat_service.generate_message(model, request),
            media_type="text/event-stream",
        )
    except APIStatusError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)
    except APIConnectionError:
        raise HTTPException(status_code=502, detail="upstream connection error")
    except AnthropicError as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.get("/models", response_model=dict[str, list[str]])
async def get_model_list() -> dict[str, list[str]]:
    try:
        list = await chat_service.get_model_list()
        return {"data": list}
    except APIStatusError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)
    except APIConnectionError:
        raise HTTPException(status_code=502, detail="upstream connection error")
    except AnthropicError as exc:
        raise HTTPException(status_code=500, detail=str(exc))
