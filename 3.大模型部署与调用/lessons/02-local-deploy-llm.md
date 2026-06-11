# 3.2 本地部署大模型

## 学习目标

这一节你要学会在自己的电脑上把一个大模型跑起来。重点是理解本地部署的两条主流路线：用 Ollama（最省心）和用 transformers（最灵活），以及怎么判断自己的机器能跑多大的模型。

## 本地部署能带来什么

- 数据不出本机，隐私可控。
- 不依赖网络和外部 API，离线也能用。
- 学习成本低，反复调试不花钱。

代价是：受限于你自己的硬件，模型不能太大，速度也比云端 GPU 慢。

## 先评估你的机器

记住一个粗略的换算：模型参数量 × 精度字节数 ≈ 需要的显存/内存。

- 7B 模型，FP16 大约需要 14GB。
- 经过 4bit 量化后，7B 大约只需 4–5GB。

所以普通笔记本（无独显或显存小）应优先选择：

- 小参数模型：0.5B / 1.5B / 3B。
- 量化版本：带 `Q4`、`int4` 字样的模型。

Apple Silicon（M 系列芯片）的 Mac 可以用统一内存跑模型，体验通常不错。

## 路线一：用 Ollama（推荐入门）

Ollama 把“下载模型 + 启动服务 + 提供接口”打包成一个工具，是本地部署最省心的方式。

安装后，拉取并运行一个模型：

```bash
ollama run qwen2.5:0.5b
```

第一次会自动下载模型，下载完直接进入对话。退出对话输入 `/bye`。

查看本地已有模型：

```bash
ollama list
```

Ollama 启动后会在本地开一个服务（默认 `http://localhost:11434`），可以用 HTTP 调用：

```bash
curl http://localhost:11434/api/generate -d '{
  "model": "qwen2.5:0.5b",
  "prompt": "用一句话介绍你自己",
  "stream": false
}'
```

`stream: false` 表示一次性返回完整结果，不流式输出。

## 路线二：用 transformers（更灵活）

如果你要研究模型细节、改推理逻辑，用 Python 直接加载更合适。先准备环境：

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install transformers accelerate torch
```

加载并推理（和 Colab 里写法一致，只是跑在本机）：

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model_name = "Qwen/Qwen2.5-0.5B-Instruct"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name, device_map="auto")

messages = [{"role": "user", "content": "你好"}]
text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
inputs = tokenizer(text, return_tensors="pt").to(model.device)
outputs = model.generate(**inputs, max_new_tokens=128)

print(tokenizer.decode(outputs[0][inputs.input_ids.shape[1]:], skip_special_tokens=True))
```

没有 GPU 时它会自动跑在 CPU 上，慢但能用，适合学习。

## 两条路线怎么选

| 需求 | 推荐 |
|------|------|
| 快速跑起来、当本地接口用 | Ollama |
| 接入前后端项目调用 | Ollama（有现成 HTTP 接口） |
| 研究模型、改推理细节 | transformers |
| 想用量化省显存 | Ollama（内置量化版本） |

学习阶段建议：先用 Ollama 跑通，再用 transformers 理解内部原理。

## 常见坑

- 模型选太大，加载时直接卡死或报内存不足，先从 0.5B 起步。
- Ollama 拉模型慢是在下载权重，耐心等待，不要反复中断。
- 用 transformers 在 CPU 上跑大模型会非常慢，属正常现象。
- 端口 `11434` 被占用时，说明 Ollama 已经在后台运行了。

## 本章练习

- 安装 Ollama，用 `ollama run qwen2.5:0.5b` 跑通一次对话。
- 用 `curl` 调用本地 `11434` 接口，让模型回答一个问题。
- 用 `ollama list` 查看本地模型，记录占用空间。
- （进阶）用 transformers 在本机加载同一个模型，对比启动速度。

## 本章小结

- 本地部署的核心约束是硬件，先评估显存/内存再选模型大小。
- Ollama 是入门首选：一条命令下载、运行、提供 HTTP 接口。
- transformers 更灵活，适合研究和定制推理。
- 学习阶段优先选小模型和量化版本，先跑通再优化。
