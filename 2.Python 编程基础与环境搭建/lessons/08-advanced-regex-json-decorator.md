# 08 闭包、装饰器、正则表达式与 JSON 进阶

## 学习目标

这一章内容偏进阶，但你现在不需要一次吃透所有细节。建议按实用价值排序：先正则，再 JSON 进阶，最后闭包和装饰器。

## 正则表达式

Python 使用 `re` 模块处理正则。

```python
import re

text = "联系我：tom@example.com"
match = re.search(r"\w+@\w+\.\w+", text)

if match:
    print(match.group())
```

常见函数：

- `re.search()`：找第一个匹配。
- `re.findall()`：找所有匹配。
- `re.sub()`：替换。

提取多个邮箱：

```python
emails = re.findall(r"\w+@\w+\.\w+", text)
```

## JSON 进阶

格式化输出：

```python
import json

data = {"name": "Tom", "skills": ["JS", "Python"]}
text = json.dumps(data, ensure_ascii=False, indent=2)
print(text)
```

`ensure_ascii=False` 可以让中文正常显示。

## 闭包

闭包是“函数里面返回另一个函数”，并且内部函数记住外部函数的变量。

```python
def create_counter():
    count = 0

    def add():
        nonlocal count
        count += 1
        return count

    return add


counter = create_counter()
print(counter())
print(counter())
```

你先理解它的用途：保存一份函数私有状态。

## 装饰器

装饰器可以在不改原函数内部代码的情况下，给函数增加额外能力。

```python
import time


def timer(func):
    def wrapper():
        start = time.time()
        result = func()
        end = time.time()
        print(f"耗时：{end - start:.4f} 秒")
        return result

    return wrapper


@timer
def say_hello():
    print("Hello")


say_hello()
```

可以把装饰器理解为 JS 里“高阶函数包一层函数”。

## 本章练习

完成 `exercises/08_advanced_practice.py`：

- 从文本里提取邮箱。
- 从文本里提取手机号。
- 把 Python 数据格式化成 JSON 字符串。
- 写一个统计函数耗时的装饰器。

## 本章小结

你需要掌握：

- 正则用于文本提取和替换。
- JSON 进阶重点是编码、缩进和嵌套结构。
- 闭包用于保存函数私有状态。
- 装饰器用于增强函数行为。
