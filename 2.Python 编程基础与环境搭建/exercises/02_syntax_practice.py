name = "Tom"
age = 18
city = "Shanghai"

print(f"大家好，我叫 {name}，今年 {age} 岁，来自 {city}")

if age >= 18:
    print("我已经成年")
else:
    print("我还未成年")

for number in range(1, 6):
    print(number)

# 进阶练习：
# 取消下面代码的注释，然后输入一个分数，观察输出结果。

score = int(input("请输入你的分数："))

if score >= 90:
    print("等级：A")
elif score >= 80:
    print("等级：B")
elif score >= 60:
    print("等级：C")
else:
    print("等级：D")
