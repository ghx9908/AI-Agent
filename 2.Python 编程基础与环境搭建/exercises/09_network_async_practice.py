import asyncio
import threading
import time
from urllib.error import URLError
from urllib.request import urlopen


def fetch_example_title():
    try:
        with urlopen("http://localhost:8090/#/login", timeout=10) as response:
            html = response.read().decode("utf-8")
    except URLError as error:
        return f"请求失败：{error}"

    start = html.find("<title>")
    end = html.find("</title>")

    if start == -1 or end == -1:
        return "未找到标题"

    return html[start + len("<title>") : end]


def thread_task(name):
    print(f"线程任务开始：{name}")
    time.sleep(1)
    print(f"线程任务结束：{name}")


async def async_task(name, delay):
    await asyncio.sleep(delay)
    return f"异步任务完成：{name}"


async def run_async_tasks():
    start = time.time()
    results = await asyncio.gather(
        async_task("A", 1),
        async_task("B", 1),
        async_task("C", 1),
    )
    end = time.time()

    print(results)
    print(f"异步任务总耗时：{end - start:.2f} 秒")


def main():
    print("网页标题：")
    print(fetch_example_title())

    threads = [
        threading.Thread(target=thread_task, args=("A",)),
        threading.Thread(target=thread_task, args=("B",)),
    ]

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()

    asyncio.run(run_async_tasks())


if __name__ == "__main__":
    main()

# 练习：
# 1. 把 example.com 换成你想测试的网站。
# 2. 新增一个同步 sleep 版本，对比同步和异步耗时。
# 3. 增加更多 async_task，观察总耗时是否明显增加。
