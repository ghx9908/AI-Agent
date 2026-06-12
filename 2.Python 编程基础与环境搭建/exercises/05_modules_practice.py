import math
from pathlib import Path


def format_user(user):
    return f"{user['name']}，{user['age']} 岁，来自 {user['city']}"


def get_project_info():
    current_dir = Path(".")
    return {
        "path": str(current_dir.resolve()),
        "exists": current_dir.exists(),
    }


def main():
    print("16 的平方根：")
    print(math.sqrt(16))

    print("当前目录信息：")
    print(get_project_info())

    user = {"name": "Tom", "age": 18, "city": "Shanghai"}
    print("用户信息：")
    print(format_user(user))


if __name__ == "__main__":
    main()

# 练习：
# 1. 新增一个 calculate_circle_area(radius) 函数，使用 math.pi。
# 2. 新增一个 get_lesson_files() 函数，返回 lessons 目录下的文件名。
# 3. 把 format_user 改成可以处理缺少 city 的用户。
