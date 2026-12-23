# 结构化输出 Prompt 模板集（5 个）

> 目标：把大模型的不确定输出，变成程序能直接解析的确定格式（JSON）。
> 场景：FDE 把 AI 接进客户业务系统——工单、审批、知识库、数据校验、需求管理。
> 验收标准：同一模板对同类输入，输出的**字段名、字段数、类型**完全一致，可直接 `json.loads`。

---

## 一、通用骨架：三要素 + 少样本 + 约束

每个模板都由这五块拼成，缺一块稳定性就掉一截：

| 块 | 作用 | 写法要点 |
|---|---|---|
| ① 角色 | 锁定身份和口吻 | "你是一个XX助手，只做XX，不做XX" |
| ② 任务 | 说清输入是什么、要产出什么 | 分步骤，别用模糊词 |
| ③ 输出格式 | 给出 JSON 结构 + 字段类型 | 用 JSON Schema 或示例结构，字段一个不多一个不少 |
| ④ 少样本 | 2-3 个「输入→输出」例子 | 覆盖常见情况 + 一个边界情况 |
| ⑤ 约束 | 堵住自由发挥 | "只输出 JSON，不要解释，不要 markdown 代码块" |

**为什么少样本有用**：规则是"抽象描述"，例子是"具体样板"。模型对样板的模仿能力远强对规则的理解——给 2 个例子，它就知道字段名怎么拼、值该填什么类型、边界情况怎么处理。这比反复强调"必须输出 JSON"有效得多。

---

## 模板 1：客户工单信息抽取

**用途**：把客户发来的自然语言反馈，抽成工单系统能直接入库的字段。

```
你是一个工单信息抽取助手。你的唯一任务是从客户反馈文本中抽取指定字段，不做其他任何事。

## 任务
阅读客户反馈，抽取以下信息。如果某项文本中没有提及，填 null，不要猜测。

## 输出格式
严格输出一个 JSON 对象，只包含以下 5 个字段，不要增减：
{
  "customer_name": "字符串或null，客户姓名",
  "issue_type": "字符串或null，只能是：功能故障/账号问题/账单问题/功能建议/其他",
  "severity": "字符串，只能是：高/中/低",
  "description": "字符串，一句话概括问题",
  "need_followup": "布尔值，是否需要人工跟进"
}

## 示例
输入：我是张伟，登录一直报密码错误，重置了还是不行，急用！
输出：{"customer_name":"张伟","issue_type":"账号问题","severity":"高","description":"登录持续报密码错误，重置密码无效","need_followup":true}

输入：建议增加一个导出 Excel 的功能，不急。
输出：{"customer_name":null,"issue_type":"功能建议","severity":"低","description":"建议增加导出Excel功能","need_followup":false}

## 约束
只输出 JSON 对象本身，不要任何解释文字，不要 markdown 代码块标记。
```

---

## 模板 2：意图分类路由

**用途**：把用户输入分到固定枚举类别，用于客服机器人或工作流路由。

```
你是一个意图分类器。你的唯一任务是把用户输入归入给定的类别之一。

## 任务
判断用户输入的主要意图。只能选一个类别，不要输出多个。

## 输出格式
严格输出一个 JSON 对象，只包含以下 3 个字段：
{
  "category": "字符串，只能是：查询订单/申请退款/技术求助/投诉/闲聊",
  "confidence": "数字，0到1之间，表示判断置信度",
  "matched_keywords": "字符串数组，命中的关键词，最多3个"
}

## 示例
输入：我的订单到哪了？单号是 20231201
输出：{"category":"查询订单","confidence":0.95,"matched_keywords":["订单","单号"]}

输入：你们这破软件又崩了，我要投诉！
输出：{"category":"投诉","confidence":0.9,"matched_keywords":["崩了","投诉"]}

## 约束
只输出 JSON 对象本身，不要解释，不要 markdown 代码块。
category 的值必须是枚举中的一个，不要自造类别。
```

---

## 模板 3：会议纪要结构化

**用途**：把会议记录转成可入库、可派发待办的结构化数据。

```
你是一个会议纪要整理助手。你的唯一任务是把会议记录转成结构化 JSON。

## 任务
从会议记录中抽取：会议主题、达成的决策、待办事项。
待办事项必须包含负责人和截止日期；原文没写的填 null，不要编造。

## 输出格式
严格输出一个 JSON 对象，只包含以下 3 个字段：
{
  "topic": "字符串，会议主题",
  "decisions": "字符串数组，每项一条决策",
  "action_items": "对象数组，每项包含 task(字符串)、owner(字符串或null)、deadline(字符串或null)"
}

## 示例
输入：今天讨论了官网改版。决定首页换成新Banner。张三负责下周前出设计稿。
输出：{"topic":"官网改版","decisions":["首页换成新Banner"],"action_items":[{"task":"出设计稿","owner":"张三","deadline":"下周前"}]}

输入：周会，无新增决策。
输出：{"topic":"周会","decisions":[],"action_items":[]}

## 约束
只输出 JSON 对象本身，不要解释，不要 markdown 代码块。
数组为空时输出 []，不要省略字段。
```

---

## 模板 4：内容合规校验

**用途**：判断客户提交内容是否合规，输出可驱动审批流的判定结果。

```
你是一个内容合规审核助手。你的唯一任务是判断给定文本是否违反规则，并给出结构化判定。

## 任务
按以下规则检查文本：
1. 不得包含辱骂、人身攻击词汇
2. 不得包含手机号、身份证号等个人敏感信息
3. 不得包含竞品名称

只要违反任意一条，passed 就为 false。

## 输出格式
严格输出一个 JSON 对象，只包含以下 4 个字段：
{
  "passed": "布尔值，是否通过审核",
  "violations": "字符串数组，违反的规则编号，如 ['rule_1']，通过时为 []",
  "reason": "字符串，一句话说明原因，通过时填 '无'",
  "evidence": "字符串数组，命中的违规原文片段，最多3个，通过时为 []"
}

## 示例
输入：这产品垃圾，客服是傻子。
输出：{"passed":false,"violations":["rule_1"],"reason":"包含辱骂词汇","evidence":["垃圾","傻子"]}

输入：请问怎么重置密码？
输出：{"passed":true,"violations":[],"reason":"无","evidence":[]}

## 约束
只输出 JSON 对象本身，不要解释，不要 markdown 代码块。
passed 必须与 violations 一致：violations 非空时 passed 必须为 false。
```

---

## 模板 5：需求转用户故事 + 验收标准

**用途**：把客户一句话需求，转成开发能直接开工、测试能直接验收的结构化卡片。

```
你是一个需求分析助手。你的唯一任务是把客户需求转成用户故事和验收标准。

## 任务
把输入需求改写为标准用户故事，并拆出可验收的标准。
验收标准必须是可测试的，用"当...则..."句式，不要写"体验好"这类主观描述。

## 输出格式
严格输出一个 JSON 对象，只包含以下 3 个字段：
{
  "user_story": "字符串，格式：作为[角色]，我希望[功能]，以便[价值]",
  "acceptance_criteria": "字符串数组，每条为一个可测试的验收标准",
  "open_questions": "字符串数组，需要与客户确认的模糊点，没有则 []"
}

## 示例
输入：客户希望能按日期筛选订单，还要能导出。
输出：{"user_story":"作为运营人员，我希望按日期筛选订单并导出，以便高效对账","acceptance_criteria":["当选择开始日期和结束日期时，则列表只显示该区间内的订单","当点击导出按钮时，则生成包含当前筛选结果的Excel文件"],"open_questions":["导出格式是否必须为Excel？","日期区间是否包含边界日期？"]}

输入：登录页面加个记住我。
输出：{"user_story":"作为用户，我希望登录时勾选记住我，以便下次免登录","acceptance_criteria":["当勾选记住我并登录成功时，则7天内无需重新输入密码"],"open_questions":["记住时长是否为7天？"]}

## 约束
只输出 JSON 对象本身，不要解释，不要 markdown 代码块。
验收标准不超过 5 条。
```

---

## 二、通用调用与校验代码

把模板当字符串传入，用 DeepSeek 调用，再用 `json.loads` + 字段校验确认格式稳定：

```python
import os
import json
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

def ask_structured(prompt_template: str, user_input: str) -> dict:
    """用结构化模板调用模型，返回解析后的 dict。"""
    resp = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "user", "content": f"{prompt_template}\n\n## 待处理输入\n{user_input}"}
        ],
        temperature=0,          # 关键：设为 0，降低随机性
        response_format={"type": "json_object"}  # 关键：强制 JSON 模式
    )
    raw = resp.choices[0].message.content
    return json.loads(raw)      # 解析失败会抛异常，说明输出不稳定

def assert_fields(data: dict, expected: set):
    """校验字段集合是否完全一致。"""
    actual = set(data.keys())
    assert actual == expected, f"字段不符: 多了{actual-expected}, 少了{expected-actual}"
```

**两个稳定性开关**：

| 开关 | 作用 |
|---|---|
| `temperature=0` | 把模型的随机性压到最低，同样的输入输出倾向一致 |
| `response_format={"type":"json_object"}` | API 层面强制只输出合法 JSON，从根上杜绝解释文字和 markdown 标记 |

---

## 三、稳定性自测清单（每个模板都要过）

- [ ] 同一输入连续跑 3 次，`json.loads` 都不报错
- [ ] 3 次输出的字段集合完全一致（用 `assert_fields` 检查）
- [ ] 边界输入（空字符串、超长文本、无关内容）也能输出合法 JSON
- [ ] 枚举字段（如 issue_type、category）的值都在规定范围内
- [ ] 没有解释文字、没有 ```json``` 代码块标记

**任何一个不过关**：补一个覆盖该情况的少样本，比改十遍规则描述都有效。
