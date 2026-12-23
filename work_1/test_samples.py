# 会议转录纪要整理器评测脚本
import json
import time
from record_meeting_minutes import call_aip, normalize, read_text

EXPECT = {

    "raw.txt": {"min_topics": 1, "min_todos": 1},

    "sample_2.txt": {"exact_todos": 0, "exact_owners": 0},

    "sample_3.txt": {"exact_todos": 2, "deadlines": 2}

}       # 每个样例判定规则

REQUIRED_KEYS = {"议题", "结论", "待办", "负责人"}    # 通用判定规则


def check(data, rule):      # 评测函数

    problems = []   # 问题列表

    if set(data.keys()) != REQUIRED_KEYS:   # 集合运算，缺漏检验

        problems.append(f"字段不符:{list(data.keys())}")

    todos = data.get("待办", [])

    owners = data.get("负责人", [])

    if "min_topics" in rule and len(data.get("议题", [])) < rule["min_topics"]:

        problems.append("议题为空")      # 判断raw文件是否有议题

    if "min_todos" in rule and len(todos) < rule["min_todos"]:

        problems.append("待办漏抽")     # 检验raw待办是否缺漏

    if "exact_todos" in rule and len(todos) != rule["exact_todos"]:

        problems.append(f"待办应为 {rule['exact_todos']} 条，实际 {len(todos)} 条")      # 判断sample_1和sample_2的待办个数是否符合预期

    if "exact_owners" in rule and len(owners) != rule["exact_owners"]:     # 检验sample_1负责人个数是否符合预期

        problems.append(f"负责人应为 {rule['exact_owners']} 条，实际 {len(owners)} 条")

    if "deadlines" in rule:

        deadline = sum(1 for t in todos if t.get("截止"))

        if deadline < rule["deadlines"]:

            problems.append(f"截止应为 {rule['deadlines']} 条，实际 {deadline} 条")   # 检验sample_2的截止时间是否符合预期

    return problems


def main():

    average = 0

    passed = 0

    print(f" 样例 | 结果 | 耗时 | 检查问题 ")

    print("-"*60)

    for name, rule in EXPECT.items():

        text = normalize(read_text(name))   # 无损规整

        t0 = time.perf_counter()    # 记录开始时刻

        data = call_aip(text)   # 调用API

        cost = time.perf_counter() - t0     # 计算耗时

        average += cost

        problems = check(data, rule)    # 开始校验

        ok = not problems  # 列表为空则true

        passed += int(ok)

        status = "通过" if ok else "未过"

        print(f" {name} | {status} | {cost:.2f}s | {problems or "无"}")

    average /= 3

    print("-"*60)

    print(f"总计:{passed}/{len(EXPECT)} 通过, 平均耗时{average:.2f}s")


if __name__ == "__main__":

    main()
