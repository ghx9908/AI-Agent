# 3.5 前后端项目环境搭建

## 学习目标

这一节你要搭好一个能调用大模型的前后端项目骨架。后端用 FastAPI 包一个接口，前端用你熟悉的方式调用它。重点是理清前后端各自的职责和它们之间的连接方式。

## 为什么要前后端分离

你已经会前端（React/Vue 这类）。调用大模型时，我们通常不让前端直接调模型 API，原因是：

- 密钥放前端会泄露，任何人打开浏览器都能看到。
- 前端不方便做鉴权、限流、日志、对话存储。

所以标准做法是：**前端调用自己的后端，后端再调用大模型**。后端起到“安全中转 + 业务处理”的作用。

```text
浏览器(前端)  →  你的后端(FastAPI)  →  大模型(Ollama / 云 API)
```

## 后端：用 FastAPI 搭骨架

FastAPI 是 Python 里写接口最常用的框架之一，简单、自带文档。先建项目和环境：

```bash
mkdir llm-server && cd llm-server
python3 -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn openai
```

写一个最小后端 `main.py`：

```python
from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI

app = FastAPI()

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")


class ChatRequest(BaseModel):
    message: str


@app.post("/api/chat")
def chat(req: ChatRequest):
    response = client.chat.completions.create(
        model="qwen2.5:0.5b",
        messages=[{"role": "user", "content": req.message}],
    )
    return {"reply": response.choices[0].message.content}
```

说明：

- `ChatRequest` 用 Pydantic 定义请求体，自动做参数校验。
- `/api/chat` 接收前端发来的消息，转发给模型，再把回答返回。

启动后端：

```bash
uvicorn main:app --reload --port 8000
```

打开 `http://localhost:8000/docs`，FastAPI 自动生成了接口文档，可以直接在线测试。

## 解决跨域（CORS）

前端和后端端口不同（如前端 5173、后端 8000），浏览器会拦截请求，需要在后端开启 CORS：

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
```

学习阶段用 `*` 放开所有来源即可，正式项目应只允许你自己的前端域名。

## 前端：调用后端接口

前端用最熟悉的 `fetch` 调用后端（这段是 JS，跑在浏览器里）：

```js
async function sendMessage(text) {
  const res = await fetch("http://localhost:8000/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message: text }),
  });
  const data = await res.json();
  console.log(data.reply);
}

sendMessage("你好");
```

注意前后端约定要一致：前端发 `{ message: ... }`，后端就用 `message` 字段接收。

## 把密钥放进环境变量

不要把密钥写死在代码里。用 `.env` 管理：

```bash
pip install python-dotenv
```

新建 `.env`（并加进 `.gitignore`，别提交到 git）：

```text
LLM_BASE_URL=http://localhost:11434/v1
LLM_API_KEY=ollama
```

代码里读取：

```python
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url=os.getenv("LLM_BASE_URL"),
    api_key=os.getenv("LLM_API_KEY"),
)
```

## 常见坑

- 前端报 CORS 错误：后端没加 `CORSMiddleware`。
- 前后端字段对不上：一方用 `message`、另一方用 `text`。
- 忘了启动 Ollama 或云服务，后端调用时连接失败。
- 把 `.env` 提交到了 git，密钥泄露。

## 本章练习

- 用 FastAPI 写出 `/api/chat` 接口，调用本地 Ollama 返回回答。
- 在 `http://localhost:8000/docs` 里测试接口能正常返回。
- 用 `fetch` 写一段前端代码调用这个接口并打印回答。
- 把 `base_url` 和 `api_key` 改为从 `.env` 读取。

## 本章小结

- 标准结构是“前端 → 自己的后端 → 大模型”，后端负责安全中转。
- 后端用 FastAPI + uvicorn，几行代码就能包出一个 `/api/chat`。
- 前后端端口不同要开启 CORS。
- 密钥放 `.env`，绝不写死在代码或提交到 git。
