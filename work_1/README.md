# 第一个作品:会议转录纪要整理器
- 该项目把带有口癖会议转录自动整理成四段式[议题/结论/待办/负责人]Markdown纪要

## 技术栈
>`Python`3.12/`Deepseek API`/结构化 `Prompt`/`JSON`/无损规整

## 数据流
![流程图](datapath.png)

## 使用说明
- [1] 安装依赖:`pip install -r requirements.txt`
- [2] 临时配置环境变量:`export DEEPSEEK_API_KEY="<你的api-key>"`说明:只能在bash命令行执行，windows命令行使用`set DEEPSEEK_API_KEY=你的api-key`
- [3] 把待整理转录保存为 `raw.txt`放在本目录
- [4] 在本目录执行:`python record_meeting_minutes.py`
- [5] 查看生成的 `minutes.md`

注意:必须先`cd`到本目录再运行，否则报 `FileNotFoundError`

## 运行评测
`python test_samples.py`
完整评测口径与结果见[eval_report.md](eval_report.md)

## 输入输出样例
- 输入:嗯，那个，我们今天呢，主要讨论一下，就是那个，官网改版的事情。啊，首先呢，张三你先说一下进度。呃，设计稿的话呢，基本上已经完成了，大概百分之八十吧。然后呢，就是，颜色方案还需要再定一下。嗯……这个颜色方案，我觉得吧，蓝色会比较好一点，对，蓝色，因为我们的品牌色就是蓝色嘛。啊对，还有那个，导出功能，客户那边提了好几次了，这个优先级要提一下。嗯，好的，那这个就张三你负责，然后呢，下周三之前给我最终稿。
- 输出:
  ```
  会议纪要
  
  议题
  官网改版
  
  结论
  颜色方案定为蓝色，因为品牌色是蓝色
  导出功能优先级需要提高
  
  待办[ ] 
  确定颜色方案并给出最终稿(负责人:张三.截止:下周三之前)
  
  负责人
  张三：负责官网改版设计稿及最终稿，下周三之前提交
  ```

## 设计说明
- `system prompt` 定全局规则，一次设定全程生效
- `response_format={"type":"json_object"} + temperature=0`保证输出稳定可解析
- `normalize()`做无损规整（断句、去空行、统一空白），不删口癖、不改语义

## 已知限制
- 单声道转录不含说话人标记，发言人归属靠转录工具或人工补充
- 依赖公网访问 `DeepSeek API`
