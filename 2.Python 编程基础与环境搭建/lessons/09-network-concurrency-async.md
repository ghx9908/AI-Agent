# 09 网络编程、并发与异步

## 学习目标

你会 JavaScript，所以这一章可以重点对比 `Promise`、`async`、`await`。Python 也支持异步，但语法和事件循环管理方式不同。

## HTTP 请求

标准库里可以用 `urllib` 发请求，实际开发更常用第三方库 `requests`。

先看标准库写法：

```python
from urllib.request import urlopen

with urlopen("https://example.com", timeout=10) as response:
    html = response.read().decode("utf-8")
    print(html[:100])
```

如果安装了 `requests`，写法更简洁：

```python
import requests

response = requests.get("https://example.com", timeout=10)
print(response.status_code)
print(response.text[:100])
```

## threading 线程

线程适合处理多个等待型任务，例如多个网络请求。

```python
import threading


def task(name):
    print(f"任务开始：{name}")


thread = threading.Thread(target=task, args=("A",))
thread.start()
thread.join()
```

## multiprocessing 进程

进程适合 CPU 密集型任务。初学阶段了解即可，不建议过早深入。

## asyncio 异步

Python 的异步入口通常是 `asyncio.run()`。

```python
import asyncio


async def main():
    print("start")
    await asyncio.sleep(1)
    print("end")


asyncio.run(main())
```

多个异步任务并发执行：

```python
import asyncio


async def fetch(name, delay):
    await asyncio.sleep(delay)
    return f"{name} done"


async def main():
    results = await asyncio.gather(
        fetch("A", 1),
        fetch("B", 1),
        fetch("C", 1),
    )
    print(results)


asyncio.run(main())
```

## 和 JavaScript 对比

JavaScript：

```js
async function main() {
  await Promise.all([taskA(), taskB()]);
}
```

Python：

```python
async def main():
    await asyncio.gather(task_a(), task_b())
```

## 本章练习

完成 `exercises/09_network_async_practice.py`：

- 用标准库请求网页标题。
- 用 `threading` 模拟多个任务。
- 用 `asyncio.gather()` 并发执行多个异步任务。
- 对比同步执行和异步执行的耗时。

## 本章小结

你需要掌握：

- HTTP 是后端、爬虫、自动化都绕不开的基础。
- `threading` 适合等待型任务。
- `asyncio` 适合大量异步 IO。
- Python 异步和 JS 异步思想相似，但运行入口不同。
