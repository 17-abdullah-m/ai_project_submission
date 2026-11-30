"""HTTP contract between Streamlit and the campus agent."""

import os
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, StringConstraints
from typing_extensions import Annotated

from agent import respond

app = FastAPI(title="Campus Helpdesk API", version="1.0.0")


class Message(BaseModel):
    role: Literal["user", "assistant"]
    content: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=4000)]


class ChatRequest(BaseModel):
    messages: list[Message] = Field(min_length=1, max_length=13)


class ChatReply(BaseModel):
    answer: str
    mode: Literal["model", "demo"]
    trace: list[dict]


@app.get("/health")
async def health() -> dict:
    return {"status": "ok", "model_configured": bool(os.getenv("OPENAI_API_KEY"))}


@app.post("/chat", response_model=ChatReply)
async def chat(request: ChatRequest) -> dict:
    roles = [item.role for item in request.messages]
    if roles[-1] != "user" or any(
        role != ("user" if index % 2 == 0 else "assistant")
        for index, role in enumerate(roles)
    ):
        raise HTTPException(422, "Start with a user message and alternate roles.")
    return await respond([item.model_dump() for item in request.messages])
