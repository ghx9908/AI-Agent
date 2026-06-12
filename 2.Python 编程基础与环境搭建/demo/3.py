# name = ['zansan','lisi',"wangwu",'lisi']
# print(name)
# print(name[2])
# name.remove("lisi")
# print(name)

# for name in name:
#     print(name)

# # name.append("Lucy")
# print(name)

# names = ["Tom", "Jerry", "Lucy"]

# for index, name in enumerate(names):
#     print(index, name)

# user = {
#     "name": "Tom",
#     "age": 18,
#     "city": "Shanghai",
# }

# print(user["name"])

# user = {"name": "Tom", "age": 18}

# user["city"] = "Shanghai"
# user["age"] = 19

# print(user)

# user["age"] = 20
# user["city"] =  'BeiJing'


# users = [
#     {"name": "Tom", "age": 18},
#     {"name": "Jerry", "age": 20},
#     {"name": "Lucy", "age": 17},
# ]

# for user in users:
#     if user["age"] >= 18:
#         print(f"{user['name']} is adult")

# numbers = [1, 2, 3, 4, 5]
# squares = [number * number for number in numbers]

# print(squares)


# users = [
#     {"name": "Tom", "age": 18},
#     {"name": "Jerry", "age": 20},
#     {"name": "Lucy", "age": 17},
# ]

# adult_users = [user for user in users if user["age"] >= 18]
# print(adult_users)

# point = (10, 20)

# x, y = point
# print(x, y)

tags = ["python", "js", "python", "html"]
unique_tags = set(tags)

print(unique_tags)


allowed_roles = {"admin", "editor"}

if "admin" in allowed_roles:
    print("allowed")
