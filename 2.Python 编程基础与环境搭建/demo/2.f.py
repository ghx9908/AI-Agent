name = "高红翔"
age = 18
is_work = True

message = f"大家好，我叫{name}，今年{age}岁，正在{is_work}工作"

print(message)


if age >= 18:
    print("我已经成年")
else:
    print("我还未成年")


score = 85

if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 60:
    print("C")
else:
    print("D")


names = ["Tom", "Jerry", "Lucy"]

for name in names:
    print(name)

for index in range(5):
    print(index)


count = 0

while count < 3:
    print(count)
    count += 1

name = input("请输入你的名字：")
print(f"你好，{name}")

age = int(input("请输入年龄："))
print(age + 1)