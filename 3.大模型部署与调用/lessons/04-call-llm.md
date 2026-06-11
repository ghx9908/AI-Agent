# 3.4 调用大模型

## 学习目标

这一节你要学会用代码调用大模型。无论模型部署在本地、云端还是用厂商托管的 API，调用方式其实高度一致。重点掌握：消息格式、调用参数、流式输出，以及 OpenAI 兼容接口这个“通用插座”。

## 调用的本质

调用大模型，本质就是发一个 HTTP 请求：你把对话内容发过去，模型把回答返回来。

绝大多数平台都兼容 **OpenAI 风格的接口**，所以你学会一套写法，就能调用几乎所有模型——只要换 `base_url` 和 `api_key`。

## 消息格式：messages

对话用一个 `messages` 列表表示，每条消息有 `role` 和 `content`：

```python
messages = [
    {"role": "system", "content": "你是一个简洁的助手"},
    {"role": "user", "content": "用一句话介绍 Python"},
]
```

- `system`：设定模型的身份和风格，可选。
- `user`：用户说的话。
- `assistant`：模型之前的回答（多轮对话时把历史放进来）。

## 用 openai 库调用（最通用）

先装库：

```bash
pip install openai
```

调用一个 OpenAI 兼容的服务：

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://你的平台/v1",
    api_key="你的密钥",
)

response = client.chat.completions.create(
    model="qwen-plus",
    messages=[
        {"role": "user", "content": "用一句话介绍 Python"},
    ],
)

print(response.choices[0].message.content)
```

记住这个结构：结果在 `response.choices[0].message.content` 里。

## 调用本地的 Ollama

前面用 Ollama 部署的模型，也提供 OpenAI 兼容接口，只要把 `base_url` 指向本地：

```python
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

response = client.chat.completions.create(
    model="qwen2.5:0.5b",
    messages=[{"role": "user", "content": "你好"}],
)

print(response.choices[0].message.content)
```

注意：本地 Ollama 不校验密钥，`api_key` 随便填一个非空字符串即可。

**这是本章最重要的一点**：本地模型、云端自部署、厂商 API，调用代码几乎一模一样，区别只在 `base_url`、`api_key`、`model`。

## 常用参数

```python
response = client.chat.completions.create(
    model="qwen2.5:0.5b",
    messages=[{"role": "user", "content": "写一句鼓励的话"}],
    temperature=0.7,
    max_tokens=200,
)
```

- `temperature`：随机性。0 更稳定、确定，1 更有创意、发散。
- `max_tokens`：限制回答的最大长度，控制成本和篇幅。

## 流式输出

像 ChatGPT 那样一个字一个字蹦出来，就是流式输出，体验更好：

```python
stream = client.chat.completions.create(
    model="qwen2.5:0.5b",
    messages=[{"role": "user", "content": "讲一个短故事"}],
    stream=True,
)

for chunk in stream:
    delta = chunk.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)
```

`stream=True` 后，结果分成很多小块（chunk）陆续返回，`end=""` 让它们连成一句话。

## 多轮对话

要让模型“记住”上文，就把历史对话都放进 `messages`：

```python
messages = [
    {"role": "user", "content": "我叫小明"},
    {"role": "assistant", "content": "你好小明"},
    {"role": "user", "content": "我叫什么名字？"},
]
```

模型本身没有记忆，是你每次把完整历史传进去，它才“记得”。

## 常见坑

- 密钥写错或没设置，会返回 401 认证失败。
- `base_url` 漏了 `/v1`，多数兼容接口都要带。
- 多轮对话忘了带历史，模型就“失忆”。
- 一次塞太长的历史会超出上下文长度，需要裁剪旧消息。

## 本章练习

- 用 `openai` 库调用本地 Ollama，让模型回答一个问题。
- 把 `temperature` 分别设为 0 和 1，对比同一个问题的回答差异。
- 改成流式输出，观察打印效果。
- 实现一个三轮的多轮对话，验证模型能记住你的名字。

## 本章小结

- 调用大模型本质是发 HTTP 请求，主流平台都兼容 OpenAI 接口。
- 对话用 `messages` 列表表示，靠 `role` 区分身份。
- 换模型/平台基本只改 `base_url`、`api_key`、`model`。
- `temperature` 控随机性，`max_tokens` 控长度，`stream=True` 开流式。
- 模型没有记忆，多轮对话靠你把历史一起传过去。
