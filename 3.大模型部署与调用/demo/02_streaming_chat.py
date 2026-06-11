"""
离线演示：模拟流式输出。

真实大模型的 stream=True 会分块返回内容。这里用生成器模拟这个过程。
"""

import time


def fake_llm_stream(prompt):
    reply = f"你刚才说：{prompt}。这是一个模拟的流式回答。"

    for char in reply:
        time.sleep(0.03)
        yield char


def main():
    prompt = "请介绍流式输出"

    print("assistant: ", end="", flush=True)
    for piece in fake_llm_stream(prompt):
        print(piece, end="", flush=True)
    print()


if __name__ == "__main__":
    main()

