# 11 SQL、NumPy 与 Pandas 导读

## 学习目标

这一章是数据分析方向的入口。你先建立整体认识，不需要一开始深入数学或复杂统计。

## SQL 核心查询

SQL 用来从数据库里查数据。

最常见语法：

```sql
SELECT name, age
FROM users
WHERE age >= 18
ORDER BY age DESC;
```

你需要先掌握：

- `SELECT`
- `FROM`
- `WHERE`
- `ORDER BY`
- `GROUP BY`
- `COUNT`
- `SUM`
- `AVG`
- `JOIN`

## NumPy

NumPy 适合做数值计算，是很多数据科学库的基础。

示例：

```python
import numpy as np

numbers = np.array([1, 2, 3, 4, 5])
print(numbers.mean())
```

你现在只需要知道：

- NumPy 的核心是数组。
- 它比普通 Python 列表更适合大量数字计算。
- Pandas 底层也大量依赖 NumPy。

## Pandas

Pandas 适合处理表格数据。

示例：

```python
import pandas as pd

df = pd.read_csv("users.csv")
print(df.head())
print(df["age"].mean())
```

你需要先掌握：

- `DataFrame`
- 读取 CSV
- 查看前几行
- 选择列
- 条件筛选
- 分组统计
- 导出 CSV

## 不装库也能先练什么

在你安装 NumPy / Pandas 前，可以先用标准库练习：

- 用 `csv` 读取表格。
- 用 `list[dict]` 表达行数据。
- 用函数计算平均值。
- 用字典做分组统计。

这些能力会直接迁移到 Pandas。

## 本章练习

完成 `exercises/11_data_analysis_intro_practice.py`：

- 使用标准库 `csv` 创建一份学生成绩数据。
- 读取 CSV。
- 计算平均分。
- 按城市统计人数。
- 输出类似数据分析报告的文本。

## 本章小结

你需要先建立顺序：

1. 先会用 Python 标准库处理表格。
2. 再学 SQL 查询数据。
3. 再学 Pandas 清洗和统计数据。
4. NumPy 后续作为数值计算基础补充。
