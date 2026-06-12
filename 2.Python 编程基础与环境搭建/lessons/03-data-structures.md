# 03 Python 数据结构

## 学习目标

这一章是 Python 基础里最重要的一章。你要掌握 `list`、`dict`、`tuple`、`set`，并能用它们表达真实业务数据。

如果用 JS 类比：

- `list` 接近 JS Array。
- `dict` 接近 JS Object / Map。
- `tuple` 接近不可变数组。
- `set` 接近 JS Set。

## list 列表

列表用来保存一组有顺序的数据。

```python
names = ["Tom", "Jerry", "Lucy"]

print(names[0])
print(len(names))
```

常见操作：

```python
names = ["Tom", "Jerry"]

names.append("Lucy")
names.remove("Tom")

print(names)
```

遍历：

```python
names = ["Tom", "Jerry", "Lucy"]

for name in names:
    print(name)
```

带索引遍历：

```python
names = ["Tom", "Jerry", "Lucy"]

for index, name in enumerate(names):
    print(index, name)
```

## dict 字典

字典用来保存键值对。

```python
user = {
    "name": "Tom",
    "age": 18,
    "city": "Shanghai",
}

print(user["name"])
```

常见操作：

```python
user = {"name": "Tom", "age": 18}

user["city"] = "Shanghai"
user["age"] = 19

print(user)
```

更安全地读取：

```python
user = {"name": "Tom"}

city = user.get("city", "Unknown")
print(city)
```

## list + dict 组合

真实开发中经常是一组对象。JS 里你可能写数组对象，Python 里通常写列表字典。

```python
users = [
    {"name": "Tom", "age": 18},
    {"name": "Jerry", "age": 20},
    {"name": "Lucy", "age": 17},
]

for user in users:
    if user["age"] >= 18:
        print(f"{user['name']} is adult")
```

## 列表推导式

列表推导式是 Python 很常用的简洁写法。

```python
numbers = [1, 2, 3, 4, 5]
squares = [number * number for number in numbers]

print(squares)
```

筛选：

```python
users = [
    {"name": "Tom", "age": 18},
    {"name": "Jerry", "age": 20},
    {"name": "Lucy", "age": 17},
]

adult_users = [user for user in users if user["age"] >= 18]
print(adult_users)
```

## tuple 元组

元组是不可变的有序数据。

```python
point = (10, 20)

x, y = point
print(x, y)
```

适合表示不应该被修改的数据，例如坐标、固定配置。

## set 集合

集合用来去重。

```python
tags = ["python", "js", "python", "html"]
unique_tags = set(tags)

print(unique_tags)
```

判断是否存在：

```python
allowed_roles = {"admin", "editor"}

if "admin" in allowed_roles:
    print("allowed")
```

## 本章练习

完成 `exercises/03_data_structures_practice.py`：

- 创建一个用户列表，每个用户包含姓名、年龄和城市。
- 打印所有用户姓名。
- 筛选成年人。
- 统计所有用户的平均年龄。
- 提取所有城市并去重。

## 本章小结

你需要重点练熟：

- `list` 保存一组数据。
- `dict` 保存一个对象。
- `list[dict]` 表达一组结构化对象。
- `set` 用来去重。
- 列表推导式用来映射和筛选。
