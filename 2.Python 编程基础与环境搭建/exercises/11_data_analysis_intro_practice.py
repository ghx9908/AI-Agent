import csv
from pathlib import Path


OUTPUT_DIR = Path("demo/data_analysis")
STUDENTS_CSV = OUTPUT_DIR / "students.csv"


def create_students_csv():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    students = [
        {"name": "Tom", "score": 90, "city": "Shanghai"},
        {"name": "Jerry", "score": 82, "city": "Beijing"},
        {"name": "Lucy", "score": 95, "city": "Shanghai"},
        {"name": "Jack", "score": 70, "city": "Hangzhou"},
    ]

    with STUDENTS_CSV.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "score", "city"])
        writer.writeheader()
        writer.writerows(students)


def read_students_csv():
    with STUDENTS_CSV.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        return [
            {
                "name": row["name"],
                "score": int(row["score"]),
                "city": row["city"],
            }
            for row in reader
        ]


def calculate_average_score(students):
    total = sum(student["score"] for student in students)
    return total / len(students)


def count_by_city(students):
    result = {}

    for student in students:
        city = student["city"]
        result[city] = result.get(city, 0) + 1

    return result


def main():
    create_students_csv()
    students = read_students_csv()

    print("数据分析报告")
    print(f"学生数量：{len(students)}")
    print(f"平均分：{calculate_average_score(students):.2f}")
    print(f"城市分布：{count_by_city(students)}")


if __name__ == "__main__":
    main()

# 练习：
# 1. 找出最高分学生。
# 2. 统计及格人数，分数 >= 60 为及格。
# 3. 按城市计算平均分。
