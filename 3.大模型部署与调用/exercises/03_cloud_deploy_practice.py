"""
3.3 云平台部署大模型练习

这份练习不直接创建云资源，避免产生费用。你要先写清楚部署步骤和成本检查项。
"""


def build_cloud_deploy_steps(public_ip):
    return [
        f"ssh root@{public_ip}",
        "nvidia-smi",
        "curl -fsSL https://ollama.com/install.sh | sh",
        "OLLAMA_HOST=0.0.0.0:11434 ollama serve",
        f"curl http://{public_ip}:11434/api/tags",
    ]


def print_cost_checklist():
    items = [
        "确认是否按量付费。",
        "确认 GPU 型号和显存是否匹配模型规模。",
        "确认安全组只放行必要端口。",
        "学习结束后关机或释放实例。",
    ]

    for item in items:
        print(f"- {item}")


def main():
    public_ip = "你的服务器公网IP"
    print("云服务器部署命令顺序：")
    for command in build_cloud_deploy_steps(public_ip):
        print(command)

    print("\n成本检查：")
    print_cost_checklist()


if __name__ == "__main__":
    main()


# 练习：
# 1. 把 public_ip 改成你的测试服务器 IP，并写出完整部署命令。
# 2. 说明为什么服务要监听 0.0.0.0。
# 3. 说明为什么正式项目不应裸露 11434 端口。
# 4. 写一条“用完即停”的个人成本提醒。

