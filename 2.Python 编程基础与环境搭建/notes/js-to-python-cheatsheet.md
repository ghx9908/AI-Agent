# JavaScript 到 Python 速查表

## 基础写法

| JavaScript | Python |
| --- | --- |
| `console.log(value)` | `print(value)` |
| `let name = "Tom"` | `name = "Tom"` |
| `const age = 18` | `age = 18` |
| `true / false` | `True / False` |
| `null` | `None` |
| `else if` | `elif` |
| `array.length` | `len(list)` |
| `array.push(item)` | `list.append(item)` |

## 命名习惯

JavaScript 常用小驼峰：

```js
const userName = "Tom";
function getUserName() {}
```

Python 常用蛇形命名：

```python
user_name = "Tom"

def get_user_name():
    return user_name
```

## 条件判断

JavaScript：

```js
if (age >= 18) {
  console.log("adult");
} else {
  console.log("child");
}
```

Python：

```python
if age >= 18:
    print("adult")
else:
    print("child")
```

## 循环

JavaScript：

```js
for (const item of items) {
  console.log(item);
}
```

Python：

```python
for item in items:
    print(item)
```

## 数组和列表

JavaScript：

```js
const names = ["Tom", "Jerry"];
names.push("Lucy");
```

Python：

```python
names = ["Tom", "Jerry"]
names.append("Lucy")
```

## 对象和字典

JavaScript：

```js
const user = {
  name: "Tom",
  age: 18,
};

console.log(user.name);
```

Python：

```python
user = {
    "name": "Tom",
    "age": 18,
}

print(user["name"])
```

## 函数

JavaScript：

```js
function add(a, b) {
  return a + b;
}
```

Python：

```python
def add(a, b):
    return a + b
```

## 字符串模板

JavaScript：

```js
const message = `${name} is ${age}`;
```

Python：

```python
message = f"{name} is {age}"
```

## Python 最需要适应的点

- 代码块靠缩进，不靠 `{}`。
- 不需要分号。
- 布尔值和空值首字母大写：`True`、`False`、`None`。
- 函数使用 `def`。
- 对象通常叫 `dict`，数组通常叫 `list`。
- Python 更鼓励直接、清晰、可读的写法。
