# 05 Python 模块与包

## 学习目标

你前面已经能在一个 `.py` 文件里写变量、列表、字典和函数。现在要学会把代码拆开，避免所有逻辑都堆在一个文件里。

在 JavaScript 里你会用 `import` / `export`；Python 里也有 `import`，只是文件和包的组织方式不同。

## 什么是模块

一个 `.py` 文件就是一个模块。

例如：

```text
user_utils.py
```

里面可以放函数：

```python
def format_user(user):
    return f"{user['name']}，{user['age']} 岁"
```

另一个文件可以导入它：

```python
from user_utils import format_user

user = {"name": "Tom", "age": 18}
print(format_user(user))
```

## 常见导入方式

导入整个模块：

```python
import math

print(math.sqrt(16))
```

从模块里导入指定内容：

```python
from math import sqrt

print(sqrt(16))
```

给模块起别名：

```python
import pathlib as pl

path = pl.Path(".")
print(path.exists())
```

## 什么是包

包通常是一个文件夹，里面包含多个模块。

```text
user_project/
  main.py
  user_utils.py
  score_utils.py
```

当项目变大后，你会继续拆：

```text
user_project/
  main.py
  users/
    __init__.py
    models.py
    services.py
```

`__init__.py` 可以先理解为“告诉 Python 这个目录可以作为包使用”。

## `if __name__ == "__main__"`

这是 Python 很常见的入口判断。

```python
def main():
    print("程序开始运行")


if __name__ == "__main__":
    main()
```

意思是：只有直接运行这个文件时，才执行 `main()`。如果这个文件被别的文件导入，就不会自动执行。

## pip 与 requirements.txt

`pip` 是 Python 安装第三方库的工具。

```bash
python3 -m pip install requests
```

把依赖写入 `requirements.txt`：

```text
requests
fastapi
uvicorn
```

别人拿到项目后，可以安装依赖：

```bash
python3 -m pip install -r requirements.txt
```

## 本章练习

完成 `exercises/05_modules_practice.py`：

- 使用 `math` 模块计算平方根。
- 使用 `pathlib` 查看当前目录。
- 把用户格式化逻辑放进函数。
- 使用 `main()` 管理程序入口。

## 本章小结

你需要掌握：

- 一个 `.py` 文件就是一个模块。
- `import` 用来复用其他模块。
- 包用于组织多个模块。
- `main()` 和 `if __name__ == "__main__"` 是脚本入口的常见写法。
