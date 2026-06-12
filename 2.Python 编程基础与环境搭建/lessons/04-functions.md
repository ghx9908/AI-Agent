# 04 Python 函数编程

## 学习目标

函数的作用是把重复逻辑封装起来。你会 JavaScript，所以可以把 Python 的 `def` 先类比成 JS 的 `function` 或箭头函数。

学完这一章，你应该能：

- 定义函数。
- 传入参数。
- 返回结果。
- 使用默认参数。
- 把数据结构处理逻辑封装成函数。

## 定义函数

Python 使用 `def` 定义函数。

```python
def say_hello():
    print("Hello Python")


say_hello()
```

JavaScript 对比：

```js
function sayHello() {
  console.log("Hello JavaScript");
}

sayHello();
```

## 参数

```python
def say_hello(name):
    print(f"Hello, {name}")


say_hello("Tom")
```

多个参数：

```python
def introduce(name, age):
    print(f"My name is {name}, I am {age} years old")


introduce("Tom", 18)
```

## 返回值

函数不只是打印，也可以返回计算结果。

```python
def add(a, b):
    return a + b


result = add(1, 2)
print(result)
```

如果没有 `return`，Python 默认返回 `None`。

## 默认参数

```python
def greet(name, language="python"):
    return f"Hello {name}, welcome to {language}"


print(greet("Tom"))
print(greet("Jerry", "JavaScript"))
```

## 关键字参数

Python 调用函数时可以指定参数名。

```python
def create_user(name, age, city):
    return {
        "name": name,
        "age": age,
        "city": city,
    }


user = create_user(name="Tom", age=18, city="Shanghai")
print(user)
```

这种写法在参数多的时候更清晰。

## 作用域

函数内部定义的变量，只在函数内部有效。

```python
def calculate_total(price, count):
    total = price * count
    return total


result = calculate_total(10, 3)
print(result)
```

不要依赖函数外部的临时变量。好的函数应该尽量通过参数拿数据，通过 `return` 返回结果。

## 处理列表数据

这是你后续写 Python 最常见的能力。

```python
def get_adult_users(users):
    return [user for user in users if user["age"] >= 18]


users = [
    {"name": "Tom", "age": 18},
    {"name": "Jerry", "age": 20},
    {"name": "Lucy", "age": 17},
]

adult_users = get_adult_users(users)
print(adult_users)
```

## 函数设计建议

- 一个函数只做一件明确的事。
- 函数名用动词开头，例如 `get_users`、`calculate_total`。
- 优先返回结果，不要只在函数里 `print()`。
- 如果函数越来越长，考虑拆成多个小函数。

## 本章练习

完成 `exercises/04_functions_practice.py`：

- 写一个 `calculate_average(numbers)` 函数。
- 写一个 `get_adult_users(users)` 函数。
- 写一个 `format_user(user)` 函数，返回用户介绍字符串。
- 写一个 `count_by_city(users)` 函数，统计每个城市有多少人。

## 本章小结

你需要掌握：

- `def` 定义函数。
- 参数用于传入数据。
- `return` 用于返回结果。
- 默认参数能简化调用。
- 函数是组织复杂代码的第一步。
