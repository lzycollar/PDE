# AI问答助手，多次回答，API服务挂了怎么办? 兜底话术+后台日志+告警

import os
from openai import OpenAI

# ai客户端实例类

client = OpenAI(

    api_key=os.getenv("DEEPSEEK_API_KEY"),  # 隐藏API_key
    # 确保API_KEY的安全

    base_url="https://api.deepseek.com"

)  # 初始化请求地址和方法


def ask_ai(prompt):
    print(f"思考中.....")

    try:  # 降级兜底

        response = client.chat.completions.create(

            model="deepseek-chat",

            messages=[{"role": "user", "content": prompt}]

        )  # 写好请求，获取调用api响应

        return response.choices[0].message.content  # 从响应中嵌套取值，取回答案文本

    except IndexError:

        print("问答失败,重试或询问管理员")

    except Exception as e:

        print(f"[后台日志] {type(e).__name__}: {e}")  # 详细留给自己

        print("服务暂时不可用，请稍后重试")  # 返回错误信息


while True:  # 多轮对话

    question = input("用户:")

    print(ask_ai(question))
