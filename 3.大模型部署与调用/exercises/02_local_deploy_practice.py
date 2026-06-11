"""
3.2 本地部署大模型练习

目标：
1. 理解本地部署前需要先评估硬件。
2. 用 Ollama 跑通一次本地模型调用。
3. 记录本机适合的模型规模。
"""


def estimate_memory(parameter_billions, precision_bytes):
    """粗略估算模型权重需要的内存/显存，单位 GB。"""
    return parameter_billions * precision_bytes


def print_model_suggestions():
    suggestions = [
        ("0.5B", "入门练习，普通电脑也比较友好"),
        ("1.5B", "轻量对话，速度和效果比较平衡"),
        ("7B Q4", "需要较多内存或显存，适合进阶练习"),
    ]

    for name, note in suggestions:
        print(f"{name}: {note}")


def main():
    print("7B FP16 约需要：", estimate_memory(7, 2), "GB")
    print("7B 4bit 约需要：", estimate_memory(7, 0.5), "GB")
    print()
    print_model_suggestions()


if __name__ == "__main__":
    main()


# 练习：
# 1. 安装 Ollama，并运行：ollama run qwen2.5:0.5b
# 2. 运行：ollama list，记录模型大小。
# 3. 用 curl 调用本地服务：
#    curl http://localhost:11434/api/generate -d '{"model":"qwen2.5:0.5b","prompt":"你好","stream":false}'
# 4. 修改 estimate_memory 的参数，估算 3B、14B 模型大约需要多少空间。

