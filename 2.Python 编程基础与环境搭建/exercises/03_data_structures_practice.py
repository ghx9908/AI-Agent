users = [
    {"name": "Tom", "age": 18, "city": "Shanghai"},
    {"name": "Jerry", "age": 20, "city": "Beijing"},
    {"name": "Lucy", "age": 17, "city": "Shanghai"},
]

print("所有用户姓名：")
for user in users:
    print(user["name"])

adult_users = [user for user in users if user["age"] >= 18]
print("成年人：")
print(adult_users)

total_age = 0
for user in users:
    total_age += user["age"]

average_age = total_age / len(users)
print(f"平均年龄：{average_age}")

cities = [user["city"] for user in users]
unique_cities = set(cities)
print("城市去重：")
print(unique_cities)

# 练习：
# 1. 新增一个用户。
# 2. 打印所有来自 Shanghai 的用户。
# 3. 找出年龄最大的用户。
