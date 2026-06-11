"""
3.4 调用大模型练习

目标：
1. 熟悉 OpenAI 兼容接口的 messages 格式。
2. 理解 base_url、api_key、model 三个配置项。
3. 练习多轮对话历史的组织方式。
"""


def build_messages(user_name):
    return [
        {"role": "system", "content": "你是一个简洁的 AI 助手"},
        {"role": "user", "content": f"我叫{user_name}"},
        {"role": "assistant", "content": f"你好，{user_name}"},
        {"role": "user", "content": "我叫什么名字？"},
    ]


def print_openai_client_template():
    template = '''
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
'''
    print(template.strip())


def main():
    messages = build_messages("小明")
    for message in messages:
        print(f"{message['role']}: {message['content']}")

    print("\n调用模板：")
    print_openai_client_template()


if __name__ == "__main__":
    main()


# 练习：
# 1. 安装 openai：pip install openai
# 2. 启动 Ollama 后，按模板调用 qwen2.5:0.5b。
# 3. 把 temperature 分别改成 0 和 1，比较回答差异。
# 4. 把 build_messages 里的名字改成你自己的名字，验证模型是否能根据历史回答。

