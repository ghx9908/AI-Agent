import csv
import json
import logging
from pathlib import Path


logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s")

OUTPUT_DIR = Path("demo/output")
USERS_JSON = OUTPUT_DIR / "users.json"
USERS_CSV = OUTPUT_DIR / "users.csv"


def save_users_to_json(users):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    text = json.dumps(users, ensure_ascii=False, indent=2)
    USERS_JSON.write_text(text, encoding="utf-8")
    logging.info("已保存 JSON：%s", USERS_JSON)


def load_users_from_json():
    try:
        text = USERS_JSON.read_text(encoding="utf-8")
    except FileNotFoundError:
        logging.error("文件不存在：%s", USERS_JSON)
        return []

    return json.loads(text)


def export_users_to_csv(users):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with USERS_CSV.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "age", "city"])
        writer.writeheader()
        writer.writerows(users)

    logging.info("已保存 CSV：%s", USERS_CSV)


def main():
    users = [
        {"name": "Tom", "age": 18, "city": "Shanghai"},
        {"name": "Jerry", "age": 20, "city": "Beijing"},
    ]

    save_users_to_json(users)
    loaded_users = load_users_from_json()
    export_users_to_csv(loaded_users)
    print(loaded_users)


if __name__ == "__main__":
    main()

# 练习：
# 1. 新增一个用户字段 email，并同步更新 CSV 表头。
# 2. 在读取 JSON 后统计平均年龄。
# 3. 故意改错 USERS_JSON 路径，观察异常日志。
