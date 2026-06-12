from pathlib import Path
import json
import logging
import csv
current_dir = Path(".")


print(current_dir.resolve())


path = Path("hello.txt")
path.write_text("Hello Python", encoding="utf-8")

content = path.read_text(encoding="utf-8")
print(content)

with open("hello.txt", "w", encoding="utf-8") as file:
    file.write("Hello Pythonxxx")



user = {"name": "Tom", "age": 18}
text = json.dumps(user, ensure_ascii=False, indent=2)
print(text)
Path("user.json").write_text(text, encoding="utf-8")

loaded_user = json.loads(Path("user.json").read_text(encoding="utf-8"))
print(loaded_user["name"])


users = [
    {"name": "Tom", "age": 18},
    {"name": "Jerry", "age": 20},
]

with open("users.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "age"])
    writer.writeheader()
    writer.writerows(users)

try:
    number = int("abc")
except ValueError:
    print("转换失败")



logging.basicConfig(level=logging.INFO)
logging.info("程序开始运行")