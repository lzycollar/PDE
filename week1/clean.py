# 会议转录清洗工具
import re

with open("../work_1/raw.txt", "r", encoding="utf-8") as f:  # 读取脏文件

    dirty = f.read()

fillers = ["嗯", "啊", "呃", "那个", "就是", "呢", "吧", "嘛", "啥嘛"]  # 明确口癖词

pattern = "(" + "|".join(fillers) + ")" + "[，,、……\\s]*"     # 正则表达式制定匹配模式

print(pattern)

print(re.compile(pattern).groups)

text = re.sub(pattern, "", dirty)   # 清洗口癖词

print(text)

text = re.sub("([。! ？])", r"\1\n", text)     # 在标点符号后面加上换行，标点符号不丢

print(re.compile("([。! ？])").groups)

print(text)

lines = [line.strip() for line in text.split("\n")]     # 将文本字符串按换行拆分，每行去掉收尾空格

print(lines)

text = "\n".join(line for line in lines if line)    # 过滤空行，换行拼回去

print(text)

with open("clean.md", "w", encoding="utf-8") as f:   # 将干净字符串文本保存

    f.write(text)

print(f"干净文本已保存在clean.md")
