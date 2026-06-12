# 01 Python 介绍与环境搭建

## 你要先知道什么

Python 是一门强调可读性和开发效率的语言。你已经会 JavaScript，所以可以把 Python 先理解为一种更适合脚本、自动化、数据处理、后端服务和 AI 工具开发的语言。

JavaScript 常见运行环境是浏览器和 Node.js；Python 常见运行环境是本地解释器、服务器、数据分析环境和自动化脚本。

## Python 可以做什么

- 写自动化脚本：批量改文件名、整理表格、抓网页数据。
- 写后端接口：例如 Flask、FastAPI。
- 做数据分析：例如 NumPy、Pandas。
- 做 AI 和机器学习：例如 PyTorch、TensorFlow。
- 写命令行工具：把重复操作自动化。

## 安装与确认

在终端运行：

```bash
python3 --version
```

如果系统把 Python 命令配置为 `python`，也可以运行：

```bash
python --version
```

macOS 上通常优先使用 `python3`。后续如果你的电脑只能用 `python3`，就把文档里的 `python` 替换成 `python3`。

## 第一个 Python 文件

新建文件：

```text
hello.py
```

写入：

```python
print("Hello Python")
```

运行：

```bash
python3 hello.py
```

你会看到：

```text
Hello Python
```

## 和 JavaScript 对比

JavaScript：

```js
console.log("Hello JavaScript");
```

Python：

```python
print("Hello Python")
```

Python 不需要分号，函数调用依然使用小括号。

## 解释器和脚本

Python 有两种常见运行方式：

1. 交互式运行：适合临时测试。
2. `.py` 文件运行：适合保存和复用。

打开交互式环境：

```bash
python3
```

退出：

```python
exit()
```

## 虚拟环境

虚拟环境用来隔离项目依赖。你可以先知道它是什么，不必第一天就深入。

创建：

```bash
python3 -m venv .venv
```

激活：

```bash
source .venv/bin/activate
```

退出：

```bash
deactivate
```

## 本章练习

完成 `exercises/01_intro_env.py`：

- 打印你的名字。
- 打印你现在正在学 Python。
- 打印一行你熟悉的 JS 技术，例如 React、Vue、Node.js。

## 本章小结

你现在需要掌握的是：

- Python 文件通常以 `.py` 结尾。
- 用 `python3 文件名.py` 运行代码。
- `print()` 类似 JS 的 `console.log()`。
- 虚拟环境 `.venv` 用来隔离依赖。
