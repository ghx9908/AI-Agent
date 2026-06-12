# 02 Python 基础语法

## 学习目标

这一章你要掌握 Python 的基础表达方式：变量、条件、循环、字符串和输入输出。你已经会 JavaScript，所以重点不是“变量是什么”，而是 Python 写法和 JS 有什么不同。

## 变量

Python 不需要 `let`、`const`、`var`。

```python
name = "Tom"
age = 18
is_student = True
```

JavaScript 对比：

```js
const name = "Tom";
const age = 18;
const isStudent = true;
```

注意：

- Python 布尔值是 `True` / `False`，首字母大写。
- Python 空值是 `None`，类似 JS 的 `null`。
- Python 常用蛇形命名：`is_student`。
- JS 常用小驼峰：`isStudent`。

## 字符串

Python 支持普通字符串和 f-string。

```python
name = "Tom"
age = 18

message = f"{name} is {age} years old"
print(message)
```

JavaScript 对比：

```js
const name = "Tom";
const age = 18;

const message = `${name} is ${age} years old`;
console.log(message);
```

Python 的 f-string 很像 JS 模板字符串。

## 条件判断

Python 使用缩进表示代码块。

```python
age = 18

if age >= 18:
    print("adult")
else:
    print("child")
```

JavaScript 对比：

```js
const age = 18;

if (age >= 18) {
  console.log("adult");
} else {
  console.log("child");
}
```

Python 没有 `{}` 包裹代码块，冒号 `:` 后面的缩进就是代码块。

## 多条件判断

```python
score = 85

if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 60:
    print("C")
else:
    print("D")
```

Python 使用 `elif`，不是 JS 的 `else if`。

## 循环

遍历列表：

```python
names = ["Tom", "Jerry", "Lucy"]

for name in names:
    print(name)
```

JavaScript 对比：

```js
const names = ["Tom", "Jerry", "Lucy"];

for (const name of names) {
  console.log(name);
}
```

指定次数循环：

```python
for index in range(5):
    print(index)
```

输出是 `0` 到 `4`，不包含 `5`。

## while 循环

```python
count = 0

while count < 3:
    print(count)
    count += 1
```

## 输入

```python
name = input("请输入你的名字：")
print(f"你好，{name}")
```

`input()` 得到的一定是字符串。如果需要数字，要手动转换：

```python
age = int(input("请输入年龄："))
print(age + 1)
```

## 常见坑

- 缩进必须统一，一般使用 4 个空格。
- `if`、`for`、`while` 后面要写冒号。
- 字符串和数字不能直接相加，需要转换类型。
- `=` 是赋值，`==` 是判断相等。

## 本章练习

完成 `exercises/02_syntax_practice.py`：

- 定义姓名、年龄、城市三个变量。
- 用 f-string 打印一句自我介绍。
- 根据年龄判断是否成年。
- 用循环打印 1 到 5。
- 输入一个分数，输出等级。
