from typing import Literal

from pydantic import BaseModel, Field


class Message(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str


class MessageRequest(BaseModel):
    messages: list[Message] = Field(min_length=1)
    max_tokens: int = 1024
    stream: bool = False

