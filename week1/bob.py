# 多轮对话机器人
import os
from openai import OpenAI

client = OpenAI(

    api_key=os.getenv("DEEPSEEK_API_KEY"),

    base_url="https://api.deepseek.com"

)  # 初始化实例类，写好请求地址

message = [{"role": "system", "content": "你是一个耐心助手，请结合我们之前的对话回答我的问题"}]  # 创建上下文列表,把模版给大模型


def ask_ai(history):  # 实例化completions类，获得响应

    try:

        resp = client.chat.completions.create(

            model="deepseek-chat",

            messages=history

        )

        return resp.choices[0].message.content

    except Exception as e:

        message.pop()   # 输入失败，撤销，避免污染历史

        print(f"调用失败,原因{e}")


print("多轮对话机器人已启动,按q退出")

print("-" * 40)

while True:

        user_input = input("你:").strip()  # 收集用户问题

        if user_input.lower() in ("q", "quit", "exit"):  # 设置退出条件，满足最低条件

            print("再见!")

            break

        message.append({"role": "user", "content": user_input})  # 把用户输入加入上下文

        answer = ask_ai(message)

        print(message)

        print(f"AI:{answer}")

        print("-"*40)


