"""
FastAPI 演示：把大模型调用封装成自己的后端接口。

运行前准备：
pip install fastapi uvicorn openai python-dotenv

启动：
uvicorn fastapi_chat_server:app --reload --port 8000

默认连接本地 Ollama：
LLM_BASE_URL=http://localhost:11434/v1
LLM_API_KEY=ollama
LLM_MODEL=qwen2.5:0.5b
"""

import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from openai import OpenAI
from pydantic import BaseModel


load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = OpenAI(
    base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
    api_key=os.getenv("LLM_API_KEY", "ollama"),
)

MODEL = os.getenv("LLM_MODEL", "qwen2.5:0.5b")


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[Message]


@app.post("/api/chat")
def chat(req: ChatRequest):
    messages = [message.model_dump() for message in req.messages]
    stream = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True,
    )

    def generate():
        for chunk in stream:
            delta = chunk.choices[0].delta.content
            if delta:
                yield delta

    return StreamingResponse(generate(), media_type="text/plain")


@app.get("/health")
def health():
    return {"status": "ok", "model": MODEL}

