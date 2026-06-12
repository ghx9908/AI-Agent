class Student:
    school = "Python School"

    def __init__(self, name):
        self.name = name
        self.scores = []

    def add_score(self, score):
        self.scores.append(score)

    def average_score(self):
        if len(self.scores) == 0:
            return 0

        return sum(self.scores) / len(self.scores)

    def report(self):
        return f"{self.name} 的平均分是 {self.average_score():.2f}"


def main():
    student = Student("Tom")
    student.add_score(90)
    student.add_score(85)
    student.add_score(95)

    print(student.school)
    print(student.report())


if __name__ == "__main__":
    main()

# 练习：
# 1. 新增一个 Course 类，保存课程名称。
# 2. 给 Student 新增 city 属性。
# 3. 新增 is_passed() 方法，平均分 >= 60 返回 True。
