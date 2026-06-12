import re

text = "联系我：tom@example.com"
match = re.search(r"\w+@\w+\.\w+", text)

if match:
    print(match.group())



import json

data = {"name": "Tom", "skills": ["JS", "Python"]}
text = json.dumps(data, ensure_ascii=False, indent=2)
print(text)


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