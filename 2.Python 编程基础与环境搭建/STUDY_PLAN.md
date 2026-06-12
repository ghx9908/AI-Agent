# Python 学习计划

适合背景：Python 0 基础，但已经会 JavaScript。

学习目标：先不追求“背完语法”，而是能用 Python 写小脚本，理解 Python 和 JavaScript 的核心差异，并逐步具备项目组织、文件处理、网络请求、异步和数据分析入门能力。

## 学习顺序

### 第一阶段：基础语法，已完成

1. `lessons/01-python-intro-env.md`
   - 理解 Python 能做什么
   - 搭建解释器、虚拟环境和运行方式
   - 明白 `.py` 文件如何执行

2. `lessons/02-python-syntax-js-compare.md`
   - 变量、条件、循环、字符串
   - 重点理解缩进语法
   - 用 JS 对比 Python 的常见写法

3. `lessons/03-data-structures.md`
   - 掌握 `list`、`dict`、`tuple`、`set`
   - 能处理一组用户、商品、订单这类结构化数据
   - 练熟增删改查和遍历

4. `lessons/04-functions.md`
   - 掌握 `def`、参数、返回值、默认参数
   - 能把重复逻辑封装成函数
   - 初步理解作用域和函数式写法

### 第二阶段：工程化基础

5. `lessons/05-modules-packages.md`
   - 学会 `import`
   - 理解模块与包
   - 使用 `main()` 管理脚本入口

6. `lessons/06-oop.md`
   - 掌握 `class`、`__init__`、`self`
   - 能用类表达学生、商品、订单这类对象
   - 理解实例属性和实例方法

7. `lessons/07-files-exceptions-logging.md`
   - 使用 `pathlib` 处理路径
   - 读写文本、JSON、CSV
   - 使用异常处理和日志

### 第三阶段：进阶语法与网络能力

8. `lessons/08-advanced-regex-json-decorator.md`
   - 使用正则提取文本
   - 掌握 JSON 进阶格式化
   - 初步理解闭包和装饰器

9. `lessons/09-network-concurrency-async.md`
   - 理解 HTTP 请求
   - 学习线程和异步
   - 对比 Python `asyncio` 与 JS `async/await`

### 第四阶段：应用方向入门

10. `lessons/10-practical-libraries-frameworks.md`
    - 了解自动化、后端、数据分析方向
    - 明确后续第三方库学习路线
    - 用标准库完成 JSON 转 CSV 工具

11. `lessons/11-sql-numpy-pandas-intro.md`
    - 了解 SQL 核心查询
    - 了解 NumPy 和 Pandas 的作用
    - 用标准库先练数据分析基础

## 每天学习节奏

每天建议 90-120 分钟：

1. 先读对应章节 20-30 分钟。
2. 手敲章节里的所有代码。
3. 完成 `exercises/` 里对应练习。
4. 把 Python 写法和 JS 写法做一次对比总结。

## 第一阶段验收标准

学完第 1-4 章后，你应该能做到：

- 使用 `python 文件名.py` 运行脚本。
- 看懂 Python 的缩进、变量、条件和循环。
- 使用 `list` 和 `dict` 组织数据。
- 编写函数处理一批数据。
- 独立完成一个“学生成绩统计”或“简单记账本”命令行小程序。

## 后续阶段验收标准

学完第 5-11 章后，你应该能做到：

- 把一个脚本拆成模块化结构。
- 使用类封装学生、商品或订单数据。
- 读写 JSON 和 CSV 文件。
- 用日志记录程序运行状态。
- 用正则从文本中提取邮箱、手机号、URL。
- 理解 Python 异步和 JS 异步的相似点。
- 写一个 JSON 转 CSV 或网页标题采集小工具。
- 看懂 SQL、NumPy、Pandas 分别解决什么问题。

## 推荐学习方式

不要只看文档。每看到一个例子，都自己改一版：

- 把变量名改成自己的业务场景。
- 把一条数据改成多条数据。
- 把打印结果改成函数返回值。
- 把 JS 中熟悉的数组对象操作翻译成 Python。

Python 的基础学习关键不是难，而是要从 JS 的 `{}`、`;`、`const/let` 思维切换到 Python 的缩进、内置数据结构和简洁表达。

## 推荐项目顺序

1. 学完第 5 章：用户信息模块化小项目
2. 学完第 6 章：学生成绩管理系统
3. 学完第 7 章：JSON 转 CSV 工具
4. 学完第 8 章：文本联系方式提取器
5. 学完第 9 章：异步批量任务模拟器
6. 学完第 10 章：商品数据导出工具
7. 学完第 11 章：学生成绩数据分析报告
