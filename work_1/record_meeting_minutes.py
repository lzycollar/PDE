# 会议纪要整理器
from openai import OpenAI
import json
import os
import re

client = OpenAI(

    api_key=os.getenv("DEEPSEEK_API_KEY"),

    base_url="https://api.deepseek.com"
)  # 发送api请求


def read_text(path):  # 读取文件函数

    with open(path, "r", encoding="utf-8") as F:

        text = F.read()

    return text


def call_aip(transcripts: str):  # 调用api,获得响应

    try:

        resp = client.chat.completions.create(

            model="deepseek-chat",

            messages=[{"role": "system", "content": read_text("prompt_2.md")}, {"role": "user", "content": transcripts}],

            temperature=0,  # 限制随机性

            response_format={"type": "json_object"}  # 规定返回类型

        )

        raw = resp.choices[0].message.content

        return json.loads(raw)  # 将json解压成python字典

    except Exception as e:      # 排除故障

        print(f"调用失败，原因:{e}")

        raise


def render_md(data_s):  # 整理文本

    lines = ["# 会议纪要\n", "## 议题"]

    for item in data_s.get("议题", []):
        lines.append(f"- {item}")

    lines.append("## 结论")

    for item in data_s.get("结论", []):
        lines.append(f"- {item}")

    lines.append("## 待办")

    for item in data_s.get("待办", []):
        owner = item.get("负责人") or "待定"

        deadline = item.get("截止") or "待定"

        lines.append(f"- [ ] {item["任务"]}(负责人:{owner}.截止:{deadline})")

    lines.append("## 负责人")

    for item in data_s.get("负责人", []):
        lines.append(f"- {item}")

    return "\n".join(lines)


def normalize(text):  # 无损规整文本

    text = re.sub("[\u3000\xa0\t]+", r" ", text)  # 统一空白

    text = re.sub("([。！？!?])", r"\1\n", text)  # 断句

    lines = [line.strip() for line in text.splitlines()]  # 对文本拆分，删除收尾空白

    text = "\n".join(line for line in lines if line)  # 再次分行

    return text


if __name__ == "__main__":
    transcript = normalize(read_text("raw.txt"))  # 读取转录文件，无损规整

    print("已转录，字数:", len(transcript))

    data = call_aip(transcript)  # 将转录文件使用ai_api处理

    print("API返回字段", list(data.keys()))

    md = render_md(data)  # 使用函数整理文件

    with open("minutes.md", "w", encoding="utf-8") as f:
        f.write(md)

    print("已生成 minutes.md")
