# 3.7 阶段实战：从 API 封装到对话机器人的端到端联调

## 学习目标

这一节是第三章的综合实战。你要把前面学的部署和调用串起来，做出一个能多轮对话的机器人：后端封装好接口、支持流式输出，前端能连续对话。重点是“跑通完整链路”，体会各模块怎么协作。

## 我们要做什么

做一个最小可用的对话机器人，链路如下：

```text
前端页面  →  POST /api/chat（带历史）  →  后端调用模型  →  流式返回  →  前端逐字显示
```

目标功能：

- 支持多轮对话（记住上下文）。
- 支持流式输出（逐字显示）。
- 密钥和配置走环境变量。

## 第一步：封装一个模型服务模块

把“怎么调用模型”单独抽成一个文件 `llm.py`，让接口层不关心细节。这呼应第二章学的“模块与包”思想——一个文件做一件事。

```python
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
    api_key=os.getenv("LLM_API_KEY", "ollama"),
)

MODEL = os.getenv("LLM_MODEL", "qwen2.5:0.5b")


def chat_stream(messages):
    stream = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True,
    )
    for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            yield delta
```

`chat_stream` 是一个生成器：模型每吐一小段，它就 `yield` 一段出去。

## 第二步：后端接口（支持多轮 + 流式）

`main.py`：

```python
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from llm import chat_stream

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[Message]


@app.post("/api/chat")
def chat(req: ChatRequest):
    messages = [m.model_dump() for m in req.messages]
    return StreamingResponse(chat_stream(messages), media_type="text/plain")
```

关键点：

- 前端发来的是 **整段对话历史** `messages`，这样模型才有上下文。
- 用 `StreamingResponse` 把生成器的内容边产出边发给前端。

启动：

```bash
uvicorn main:app --reload --port 8000
```

## 第三步：前端连续对话

前端维护一个 `messages` 数组，每轮把用户输入和模型回答都存进去（这段是浏览器里的 JS）：

```js
const messages = [];

async function ask(text) {
  messages.push({ role: "user", content: text });

  const res = await fetch("http://localhost:8000/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ messages }),
  });

  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let reply = "";

  while (true) {
    const { value, done } = await reader.read();
    if (done) break;
    const piece = decoder.decode(value);
    reply += piece;
    process.stdout?.write?.(piece); // 浏览器里改成更新页面 DOM
  }

  messages.push({ role: "assistant", content: reply });
}
```

流程是：把用户消息加进历史 → 发请求 → 用 reader 逐块读取流 → 拼成完整回答 → 再把回答存回历史。这样下一轮就带着完整上下文。

## 第四步：联调与排错

按这个顺序自检，定位问题：

1. 模型服务通不通？先 `curl http://localhost:11434/api/tags`。
2. 后端通不通？打开 `http://localhost:8000/docs` 测 `/api/chat`。
3. 前端到后端通不通？看浏览器控制台有没有 CORS 或 404。
4. 多轮记不住？检查前端是否把历史完整传了过去。

这种“分段验证”的排错思路，比一上来就猜哪里错了高效得多。

## 进一步可以做的

- 给后端加简单鉴权（校验一个 token）。
- 加日志，记录每次请求和耗时。
- 把对话历史存数据库，刷新页面也不丢。
- 历史太长时裁剪最早的几条，避免超出上下文长度。

## 本章练习

- 把模型调用封装成独立的 `llm.py` 模块。
- 实现支持多轮 + 流式的 `/api/chat` 接口。
- 写前端代码维护 `messages`，验证机器人能记住前面说过的内容。
- 故意关掉 Ollama，按四步排错法定位“后端调用失败”出在哪一环。

## 本章小结

- 完整链路：前端（管历史）→ 后端（封装+流式）→ 模型。
- 把模型调用抽成独立模块，接口层只管收发。
- 多轮靠前端传完整历史，流式靠 `StreamingResponse` + 生成器。
- 联调用“分段验证”：模型→后端→前端，逐段确认更快定位问题。

## 第三章总结

到这里你已经走完“部署 → 调用 → 工程化 → 实战”的完整路径：

- 学习用 Colab（3.1），调试用本地（3.2），上线用云平台（3.3）。
- 调用大模型有统一套路，认准 OpenAI 兼容接口（3.4）。
- 用 FastAPI 把模型包成自己的后端，前端安全调用（3.5）。
- 私有化部署按需选型：本地、容器、推理框架（3.6）。
- 最后把一切串成一个端到端的对话机器人（3.7）。
