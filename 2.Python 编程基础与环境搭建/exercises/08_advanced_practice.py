import json
import re
import time


def timer(func):
    def wrapper():
        start = time.time()
        result = func()
        end = time.time()
        print(f"函数耗时：{end - start:.4f} 秒")
        return result

    return wrapper


def extract_emails(text):
    return re.findall(r"[\w.-]+@[\w.-]+\.\w+", text)


def extract_phone_numbers(text):
    return re.findall(r"1[3-9]\d{9}", text)


def format_json(data):
    return json.dumps(data, ensure_ascii=False, indent=2)


@timer
def main():
    text = "联系 Tom: tom@example.com，电话 13800138000；联系 Jerry: jerry@test.com。"

    print("邮箱：")
    print(extract_emails(text))

    print("手机号：")
    print(extract_phone_numbers(text))

    data = {
        "title": "Python 进阶练习",
        "emails": extract_emails(text),
        "phones": extract_phone_numbers(text),
    }

    print("JSON：")
    print(format_json(data))


if __name__ == "__main__":
    main()

# 练习：
# 1. 新增 extract_urls(text)，提取 http/https 链接。
# 2. 修改 timer，让它支持带参数的函数。
# 3. 新增一个闭包 create_counter()，每次调用返回递增数字。
