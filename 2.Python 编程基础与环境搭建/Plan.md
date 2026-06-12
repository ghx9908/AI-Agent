[MODE: PLAN]

快乐程序员，你会 JS，这是很大的优势。Python 你不用从“编程是什么”开始，而是要重点建立：**语法差异、Pythonic 思维、标准库、文件/网络/异步、数据处理能力**。

建议按你 `readme.md` 里的目录学，但顺序稍微优化一下。

## 学习路线

```mermaid
flowchart TD
    A[第1阶段: 环境与语法] --> B[第2阶段: 数据结构与函数]
    B --> C[第3阶段: 面向对象与模块]
    C --> D[第4阶段: 文件/异常/日志]
    D --> E[第5阶段: 网络/并发/异步]
    E --> F[第6阶段: 常用库与小项目]
    F --> G[第7阶段: 数据分析方向 NumPy/Pandas/SQL]
```

## 第1阶段：先快速入门 Python 基础

目标：能写简单脚本，理解 Python 和 JS 的核心差异。

重点学：

- Python 安装、解释器、虚拟环境 `venv`
- 变量、数字、字符串、布尔值
- `if / elif / else`
- `for / while`
- 缩进语法
- `print()`、`input()`
- Python 没有 `{}` 控制代码块，靠缩进
- Python 的 `None` 类似 JS 的 `null`

你会 JS，所以可以这样类比：

```python
# Python
name = "Tom"

if name == "Tom":
    print("hello")
```

```js
// JavaScript
const name = "Tom";

if (name === "Tom") {
  console.log("hello");
}
```

建议时间：2-3 天。

## 第2阶段：数据结构和函数

这是 Python 最重要的基础。

重点学：

- `list`：类似 JS 数组
- `dict`：类似 JS 对象 / Map
- `tuple`：不可变数组
- `set`：去重集合
- 函数 `def`
- 参数、默认值、返回值
- 列表推导式
- 解包：`a, b = [1, 2]`

这一阶段你要特别熟练：

```python
users = [
    {"name": "Tom", "age": 18},
    {"name": "Jerry", "age": 20},
]

names = [user["name"] for user in users]
print(names)
```

建议时间：4-6 天。

## 第3阶段：模块、包、面向对象

目标：能把代码拆开，不再只写一个文件。

重点学：

- `import`
- 自己创建模块
- 包目录结构
- `class`
- `__init__`
- 实例方法
- 继承先了解，不要一开始深挖

你可以把 Python 的类和 JS class 对比学：

```python
class User:
    def __init__(self, name):
        self.name = name

    def say_hi(self):
        print(f"Hi, {self.name}")
```

建议时间：4-5 天。

## 第4阶段：文件、异常、日志

这是从“会语法”到“能写实用脚本”的关键。

重点学：

- 读写 txt/json/csv
- `with open(...)`
- `try / except`
- `logging`
- 路径处理：`pathlib`
- JSON：`json.loads()` / `json.dumps()`

练习项目：

- 批量读取文件夹里的文件名
- 把 JSON 数据转成 CSV
- 写一个日志记录脚本运行结果

建议时间：4-6 天。

## 第5阶段：网络、并发、异步

你会 JS，所以这里可以重点类比 `Promise / async / await`。

重点学：

- HTTP 基础
- `requests`
- Socket 了解即可
- 线程 `threading`
- 进程 `multiprocessing`
- `asyncio`
- `async def`
- `await`

Python 异步和 JS 很像，但生态和写法不同。

```python
import asyncio

async def main():
    print("start")
    await asyncio.sleep(1)
    print("end")

asyncio.run(main())
```

建议时间：5-7 天。

## 第6阶段：实用库与框架

看你之后想走什么方向。

如果想做后端：

- `FastAPI`
- `Flask`
- `SQLAlchemy`
- `pydantic`

如果想做自动化：

- `requests`
- `beautifulsoup4`
- `selenium`
- `openpyxl`

如果想做数据分析：

- `NumPy`
- `Pandas`
- `Matplotlib`
- SQL

建议先选一个方向，不要同时全学。

## 你的学习节奏

每天建议这样安排：

1. 30 分钟看概念
2. 60 分钟敲代码
3. 30 分钟做练习
4. 10 分钟总结 JS 和 Python 的不同点

每学完一个主题，都做一个小练习，不要只看。

## 推荐项目顺序

1. 猜数字小游戏
2. 记账本命令行程序
3. 文件批量重命名工具
4. JSON 转 CSV 工具
5. 天气查询 CLI
6. 简单 FastAPI 接口
7. 爬取网页标题并保存到 CSV
8. Pandas 分析一份表格数据

你现在最适合从 `readme.md` 的第 1、2、3、4、8、10 项开始，然后再进入网络、异步和数据分析。重点不是“看完目录”，而是每一章都能写出一个小工具。