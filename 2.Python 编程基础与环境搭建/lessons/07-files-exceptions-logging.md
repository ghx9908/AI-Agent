# 07 文件操作、异常处理与日志

## 学习目标

这一章是从“会写语法”到“能写实用脚本”的关键。你要学会读写文件、处理错误、记录程序运行过程。

## 路径处理

推荐使用 `pathlib`。

```python
from pathlib import Path

current_dir = Path(".")
print(current_dir.resolve())
```

拼接路径：

```python
data_file = Path("data") / "users.json"
```

## 读写文本文件

写文件：

```python
from pathlib import Path

path = Path("hello.txt")
path.write_text("Hello Python", encoding="utf-8")
```

读文件：

```python
content = path.read_text(encoding="utf-8")
print(content)
```

## with open

`with` 会自动关闭文件。

```python
with open("hello.txt", "w", encoding="utf-8") as file:
    file.write("Hello Python")
```

## JSON

Python 的 `dict` 和 JSON 很容易互相转换。

```python
import json

user = {"name": "Tom", "age": 18}
text = json.dumps(user, ensure_ascii=False, indent=2)
print(text)
```

保存 JSON：

```python
from pathlib import Path

Path("user.json").write_text(text, encoding="utf-8")
```

读取 JSON：

```python
loaded_user = json.loads(Path("user.json").read_text(encoding="utf-8"))
print(loaded_user["name"])
```

## CSV

CSV 适合表格数据。

```python
import csv

users = [
    {"name": "Tom", "age": 18},
    {"name": "Jerry", "age": 20},
]

with open("users.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "age"])
    writer.writeheader()
    writer.writerows(users)
```

## 异常处理

```python
try:
    number = int("abc")
except ValueError:
    print("转换失败")
```

不要把所有错误都用一个空 `except` 吃掉。错误应该被理解和记录。

## 日志

`print()` 适合学习和临时调试，`logging` 更适合正式脚本。

```python
import logging

logging.basicConfig(level=logging.INFO)
logging.info("程序开始运行")
```

## 本章练习

完成 `exercises/07_files_exceptions_logging_practice.py`：

- 创建一个输出目录。
- 保存用户数据到 JSON。
- 再读取 JSON。
- 导出 CSV。
- 使用异常处理避免文件不存在时报错。
- 使用日志记录流程。

## 本章小结

你需要掌握：

- `pathlib.Path` 处理路径。
- `read_text()` / `write_text()` 读写文本。
- `json` 处理结构化数据。
- `csv` 处理表格数据。
- `try / except` 处理可预期错误。
- `logging` 记录程序运行状态。
