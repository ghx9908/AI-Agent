"""
3.1 Colab 部署学习大模型练习

说明：
这份练习主要在 Google Colab Notebook 中完成。你可以把下面的代码块复制到
Colab 的不同单元格中运行。
"""


def print_colab_checklist():
    steps = [
        "1. 打开 Colab，新建 Notebook。",
        "2. 代码执行程序 -> 更改运行时类型 -> 选择 GPU。",
        "3. 运行 !nvidia-smi，确认能看到显卡信息。",
        "4. 安装 transformers、accelerate、torch。",
        "5. 加载 Qwen/Qwen2.5-0.5B-Instruct 并完成一次推理。",
    ]

    for step in steps:
        print(step)


if __name__ == "__main__":
    print_colab_checklist()


# Colab 单元格参考：
#
# !nvidia-smi
#
# !pip install -q transformers accelerate torch
#
# from transformers import AutoModelForCausalLM, AutoTokenizer
# import torch
#
# model_name = "Qwen/Qwen2.5-0.5B-Instruct"
# tokenizer = AutoTokenizer.from_pretrained(model_name)
# model = AutoModelForCausalLM.from_pretrained(
#     model_name,
#     torch_dtype=torch.float16,
#     device_map="auto",
# )
#
# messages = [{"role": "user", "content": "请用三点说明 Python 适合做 AI 开发的原因"}]
# text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
# inputs = tokenizer(text, return_tensors="pt").to(model.device)
# outputs = model.generate(**inputs, max_new_tokens=256)
# reply = tokenizer.decode(outputs[0][inputs.input_ids.shape[1]:], skip_special_tokens=True)
# print(reply)

