"""
离线演示：模拟一次大模型调用。

这个 demo 不依赖真实模型，先帮助你理解 messages -> reply 的基本结构。
"""


def mock_chat_completion(messages):
    last_user_message = ""

    for message in reversed(messages):
        if message["role"] == "user":
            last_user_message = message["content"]
            break

    return {
        "choices": [
            {
                "message": {
                    "role": "assistant",
                    "content": f"我收到了你的问题：{last_user_message}",
                }
            }
        ]
    }


def main():
    messages = [
        {"role": "system", "content": "你是一个简洁的 AI 助手"},
        {"role": "user", "content": "用一句话介绍大模型调用"},
    ]

    response = mock_chat_completion(messages)
    reply = response["choices"][0]["message"]["content"]
    print(reply)


if __name__ == "__main__":
    main()

