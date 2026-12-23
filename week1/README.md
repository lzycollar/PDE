# Week 1 · Python 与 AI API 入门作品集

> FDE（AI 交付工程师）零基础学习路线 · 第 1 周产出
> 目标岗位：AI 交付工程师 / FDE / AI 应用工程师

## 这一周做了什么

从零开始，7 天产出 6 个可运行脚本，覆盖 Python 基础语法、文件处理、HTTP/API 调用与大模型接入。

| 脚本 | 练的知识点 | 解决什么问题 |
|---|---|---|
| `hello_ai.py` | 类与实例、函数、try-except、多轮对话 | 调用 DeepSeek API 的问答助手，带降级兜底 |
| `info_card.py` | 变量、类型、字符串、f-string | 个人信息卡片，改变量输出自动变 |
| `todo.py` | 列表、字典、for、增删改查 | 命令行待办清单，可增删查改 |
| `batch_report.py` | 文件读写、glob、strip、f-string | 批量统计文件字数行数，生成 Markdown 报告 |
| `api_demo.py` | requests、HTTP 状态码、JSON 解析 | 手写 HTTP 请求调 API，解析嵌套 JSON 写入报告 |
| `test.py` | 列表装字典、for 循环练习 | 批量统计练习 + 字典取值练习 |

## 附带的真实产出文件

- [answer.md] — 一次真实 API 调用的原始返回记录（含状态码、JSON、解析结果）
- [report.md] — 批量字数统计报告
- [request.md] — API 响应字段的逐项解析

## 技术栈

- Python 3.12.4
- OpenAI SDK（兼容 DeepSeek API）
- requests

## 安全说明

API Key 不写死在代码里，全部通过环境变量 `DEEPSEEK_API_KEY` 读取：

```python
import os
api_key = os.getenv("DEEPSEEK_API_KEY")
```

`.gitignore` 已排除 `venv/`、`.idea/`、`__pycache__/` 和密钥文件。

## 运行方式

本机已验证环境：Windows + Anaconda `test1`（Python 3.12.4），PyCharm 运行。

```bash
# 1) 进入项目目录
cd pythonProject2

# 2) 装依赖（清单在本仓库 requirements.txt）
python -m pip install -r requirements.txt

# 3) 设置 API Key（把下面换成你自己的 Key，二选一）
#    Windows PowerShell：
$env:DEEPSEEK_API_KEY="sk-你的Key"
#    Windows CMD：
set DEEPSEEK_API_KEY=sk-你的Key

# 4) 运行（任选一个脚本）
python hello_ai.py
python api_demo.py
```

> 所有脚本通过环境变量 `DEEPSEEK_API_KEY` 读取密钥，代码里没有硬编码。没设这个变量会读到 `None`，导致 401 报错——这是故意的设计，不是 bug。
