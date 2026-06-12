# 06 Python 面向对象编程

## 学习目标

面向对象不是为了把代码写复杂，而是为了把“数据”和“操作数据的方法”放在一起。

你会 JavaScript，可以把 Python 的 `class` 和 JS 的 `class` 对比学习。区别是 Python 的实例方法第一个参数通常写 `self`。

## 定义类

```python
class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"我叫 {self.name}，今年 {self.age} 岁"


user = User("Tom", 18)
print(user.introduce())
```

## self 是什么

`self` 表示当前对象自己。

```python
self.name = name
```

意思是：把传进来的 `name` 保存到当前对象的 `name` 属性上。

JS 中你会写：

```js
this.name = name;
```

Python 中对应的是：

```python
self.name = name
```

## 实例属性和实例方法

实例属性是对象自己的数据：

```python
user.name
user.age
```

实例方法是对象能做的事情：

```python
user.introduce()
```

## 类属性

类属性属于类本身，所有实例共享。

```python
class Student:
    school = "Python School"

    def __init__(self, name):
        self.name = name
```

## 简单继承

继承可以让一个类复用另一个类的能力。

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."


class Dog(Animal):
    def speak(self):
        return "汪汪"
```

你现在只需要知道继承的基本形式，不建议一开始写很多层继承。

## 什么时候使用类

适合用类的场景：

- 数据和行为天然绑定，例如学生、订单、商品。
- 同一类对象会创建很多个。
- 你需要维护对象状态，例如余额、成绩、库存。

不一定要用类的场景：

- 只是简单计算。
- 只是处理一批字典数据。
- 一个函数就能表达清楚。

## 本章练习

完成 `exercises/06_oop_practice.py`：

- 创建 `Student` 类。
- 保存学生姓名和成绩列表。
- 添加成绩。
- 计算平均分。
- 输出学生报告。

## 本章小结

你需要掌握：

- `class` 定义类。
- `__init__` 初始化对象。
- `self` 类似 JS 的 `this`。
- 实例方法用于描述对象行为。
- 继承先理解基本用法，不要过度使用。
