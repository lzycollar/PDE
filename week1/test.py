# 批量处理文件得到字数行数基本文件信息报告文件
import glob

files = glob.glob("venv/*.cfg")  # 按搜索规则获取符合条件的文件地址
print(files)

rows = []

for path in files:
    with open(path, "r", encoding="utf-8") as f:  # 读取文件内容，并自动关闭文件

        text = f.read()

    chars = len(text.strip())  # 数文件总字数，去除字符串结尾隐藏换行

    lines = len(text.strip().splitlines())  # 数文件行数

    rows.append((path, chars, lines))  # 把统计结果存入rows列表中

    print(f"{path}:{chars}字符")

report = "# 文件字数统计报告\n\n| 文件 | 字符数 | 行数 |\n|---|---|---|\n"

for path, chars, lines in rows:
    report += f"|{path}|{chars}|{lines}\n"  # 将rows列表里的统计结果整合成报告

with open("report.md", "w", encoding="utf-8") as f:  # 讲结果写入report文件中

    f.write(report)

print("报告已经生成report.md")

test = []

test.append({"name": "lzy", "age": 24})
print(test[0]["name"])


