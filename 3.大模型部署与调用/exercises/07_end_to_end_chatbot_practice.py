"""
3.7 端到端对话机器人联调练习

目标：
理解完整链路：前端保存历史 -> 后端接收 messages -> 模型生成 -> 流式返回。
"""


def append_user_message(messages, text):
    messages.append({"role": "user", "content": text})
    return messages


def append_assistant_message(messages, text):
    messages.append({"role": "assistant", "content": text})
    return messages


def trim_messages(messages, max_messages=6):
    """保留最近几条消息，避免历史无限增长。"""
    return messages[-max_messages:]


def print_debug_checklist():
    checks = [
        "1. 模型服务：curl http://localhost:11434/api/tags",
        "2. 后端接口：http://localhost:8000/docs",
        "3. 前端请求：检查浏览器 Network 和 Console",
        "4. 多轮上下文：确认前端每次都发送完整 messages",
    ]

    for check in checks:
        print(check)


def main():
    messages = []
    append_user_message(messages, "我叫小明")
    append_assistant_message(messages, "你好，小明")
    append_user_message(messages, "我叫什么？")

    print("当前对话历史：")
    for message in messages:
        print(f"{message['role']}: {message['content']}")

    print("\n联调检查清单：")
    print_debug_checklist()


if __name__ == "__main__":
    main()


# 练习：
# 1. 实现 llm.py 中的 chat_stream(messages)。
# 2. 用 FastAPI StreamingResponse 返回流式文本。
# 3. 前端用 readable stream 逐块读取并更新页面。
# 4. 故意关掉 Ollama，按检查清单定位错误发生在哪一层。
# 5. 调用 trim_messages，观察只保留最近消息后的上下文变化。

