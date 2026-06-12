def calculate_average(numbers):
    if len(numbers) == 0:
        return 0

    total = 0
    for number in numbers:
        total += number

    return total / len(numbers)


def get_adult_users(users):
    return [user for user in users if user["age"] >= 18]


def format_user(user):
    return f"{user['name']}，{user['age']} 岁，来自 {user['city']}"


def count_by_city(users):
    result = {}

    for user in users:
        city = user["city"]
        if city in result:
            result[city] += 1
        else:
            result[city] = 1

    return result


users = [
    {"name": "Tom", "age": 18, "city": "Shanghai"},
    {"name": "Jerry", "age": 20, "city": "Beijing"},
    {"name": "Lucy", "age": 17, "city": "Shanghai"},
]

ages = [user["age"] for user in users]

print("平均年龄：")
print(calculate_average(ages))

print("成年人：")
print(get_adult_users(users))

print("用户介绍：")
for user in users:
    print(format_user(user))

print("城市统计：")
print(count_by_city(users))

# 练习：
# 1. 新增一个 calculate_total(numbers) 函数。
# 2. 新增一个 get_user_names(users) 函数，只返回姓名列表。
# 3. 新增一个 get_users_by_city(users, city) 函数。
