"""
3.6 私有化部署路线选型练习

目标：
根据场景选择部署路线，而不是一上来就使用最复杂的框架。
"""


def choose_route(scenario):
    routes = {
        "learning": "本地直跑：Ollama",
        "team": "容器化：Docker + Ollama",
        "production": "专业推理框架：vLLM / TGI",
        "cpu": "轻量量化：llama.cpp",
    }
    return routes.get(scenario, "先明确显存、并发、合规和运维能力")


def print_scenarios():
    scenarios = {
        "learning": "个人学习，快速跑通一个模型",
        "team": "团队成员要复现同一套环境",
        "production": "生产环境高并发访问",
        "cpu": "只有 CPU 或低配设备",
    }

    for key, description in scenarios.items():
        print(f"{description} -> {choose_route(key)}")


def main():
    print_scenarios()


if __name__ == "__main__":
    main()


# 练习：
# 1. 给 choose_route 新增一个 "sensitive_data" 场景，表示数据不能出内网。
# 2. 写出 Docker 运行 Ollama 并启用 GPU 的命令。
# 3. 说明 vLLM 相比 Ollama 的主要优势。
# 4. 用自己的话解释“先 Ollama 跑通，再 Docker 固化，再按需上 vLLM”。

