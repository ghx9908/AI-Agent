# 3.1 Colab 部署学习大模型

## 学习目标

这一节你要学会用 Google Colab 把一个开源大模型跑起来。重点不是“写多复杂的代码”，而是理解：为什么先用 Colab、Colab 提供了什么、怎么在云端拿到一块免费 GPU 并加载模型做推理。

## 为什么先用 Colab

本地部署大模型的最大门槛是显卡。很多同学的电脑没有独立 GPU，加载一个 7B 模型就会爆显存。

Colab 是 Google 提供的在线 Notebook 环境，特点是：

- 免费就能用一块 GPU（通常是 T4，约 16GB 显存）。
- 不用在本地装 CUDA、PyTorch，环境已经准备好。
- 适合“学习和试跑”，不适合长期跑生产服务。

一句话：Colab 是你学习大模型部署的“免费练习场”。

## 打开 Colab 并开启 GPU

1. 打开 [Google Colab](https://colab.research.google.com/)，新建一个 Notebook。
2. 菜单：`代码执行程序` → `更改运行时类型`。
3. 硬件加速器选择 `GPU`，保存。

确认 GPU 是否生效，在单元格运行：

```python
!nvidia-smi
```

如果输出里出现 `Tesla T4` 或类似显卡信息，说明 GPU 已经分配给你了。

## Notebook 的基本用法

Colab 的每个“单元格”可以单独运行：

- 以 `!` 开头的是 shell 命令（等价于在终端敲命令）。
- 普通行是 Python 代码。
- `Shift + Enter` 运行当前单元格。

例如安装依赖：

```python
!pip install -q transformers accelerate torch
```

`-q` 表示安静模式，少打印日志。

## 加载一个小模型做推理

我们用 Hugging Face 的 `transformers` 加载一个小的对话模型，先跑通流程：

```python
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

model_name = "Qwen/Qwen2.5-0.5B-Instruct"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype=torch.float16,
    device_map="auto",
)
```

说明：

- `device_map="auto"` 会自动把模型放到 GPU 上。
- `torch_dtype=torch.float16` 用半精度，省一半显存。
- 第一次运行会从网上下载模型权重，需要等一会儿。

## 发起一次对话

```python
messages = [
    {"role": "user", "content": "用一句话介绍你自己"}
]

text = tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True,
)

inputs = tokenizer(text, return_tensors="pt").to(model.device)
outputs = model.generate(**inputs, max_new_tokens=128)

reply = tokenizer.decode(outputs[0][inputs.input_ids.shape[1]:], skip_special_tokens=True)
print(reply)
```

这段代码做了四件事：把对话格式化成模型能懂的文本、转成张量、让模型生成、再把结果解码成中文。

## 常见坑

- 选了 GPU 但没保存运行时，模型会跑在 CPU 上，非常慢。
- 模型选太大（比如 14B）会直接 `CUDA out of memory`，学习阶段先用 0.5B / 1.5B。
- Colab 闲置一段时间会自动断开，变量和已下载的模型会丢失，需要重新运行。
- 下载模型慢是正常的，权重通常是几个 GB。

## 本章练习

在 Colab 新建 Notebook，完成：

- 开启 GPU 并用 `!nvidia-smi` 确认显卡。
- 安装 `transformers`，加载 `Qwen/Qwen2.5-0.5B-Instruct`。
- 让模型回答“请用三点说明 Python 适合做 AI 开发的原因”。
- 把 `max_new_tokens` 改成 256，观察回答长度变化。

## 本章小结

- Colab 是免费的云端 Notebook，适合学习阶段试跑大模型。
- 用前先在“更改运行时类型”里开启 GPU。
- `!` 开头是 shell 命令，其余是 Python。
- 用 `transformers` 三步走：加载分词器和模型 → 格式化对话 → `generate` 生成。
- Colab 会断开，重要的不是保存模型，而是保存好你的 Notebook 代码。
