# 10 实用库与框架

## 学习目标

这一章不是让你一次学完所有库，而是建立方向感：Python 能做什么、每个方向先学哪些库。

## 自动化方向

适合目标：处理文件、表格、网页、重复工作。

优先学习：

- `pathlib`：路径处理。
- `json`：JSON 数据。
- `csv`：表格文本。
- `openpyxl`：Excel 文件。
- `requests`：HTTP 请求。
- `beautifulsoup4`：网页解析。

练习项目：

- 批量重命名文件。
- JSON 转 CSV。
- 抓取网页标题。
- 读取 Excel 并生成统计结果。

## 后端方向

适合目标：写 API、服务端应用、接口服务。

优先学习：

- `FastAPI`
- `uvicorn`
- `pydantic`
- SQL 基础
- 数据库连接

最小 FastAPI 示例：

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Hello FastAPI"}
```

运行：

```bash
uvicorn main:app --reload
```

## 数据分析方向

适合目标：处理表格、报表、数据清洗、数据可视化。

优先学习：

- SQL
- `NumPy`
- `Pandas`
- `Matplotlib`

练习项目：

- 读取 CSV。
- 统计分组数据。
- 计算平均值、最大值、最小值。
- 画简单折线图或柱状图。

## 你当前推荐路线

因为你会 JavaScript，建议先走：

1. 自动化脚本
2. HTTP 请求
3. FastAPI 入门
4. 数据分析入门

这样你的 JS 经验能迁移到接口、JSON、异步和前后端理解上。

## 本章练习

完成 `exercises/10_practical_libraries_practice.py`：

- 用标准库模拟一个 JSON 转 CSV 工具。
- 用函数拆分读取、转换、保存流程。
- 预留第三方库学习清单。

## 本章小结

你不需要一次学完所有库。先用项目带动学习，遇到真实需求再补对应库。
