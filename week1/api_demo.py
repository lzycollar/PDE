# 得到api调用的底层信息，方便排查故障
import requests

import os

url = "https://api.deepseek.com/chat/completions"   # 请求目标地址

question = "用一句话解释盛世HTTP状态码"    # 我的请求内容

headers = {
    "Authorization": f"Bearer {os.getenv("DEEPSEEK_API_KEY")}",
    "Content-Type": "application/json"
}
# 我的个人配置信息

payload = {
    "model": "deepseek-chat",
    "messages": [{"role": "user", "content": question}]
}
# 请求主体

resp = requests.post(url, headers=headers, json=payload, timeout=30)    # 发送请求

print(f"状态码:{resp.status_code}")

if resp.status_code == 200:
    result = resp.json()
    print(result)
    answer = result["choices"][0]["message"]["content"]  # 得到想要的数据

    with open("answer.md", "w", encoding="utf-8") as f:

        f.write(f"""# API 调用实录
        
        问题:{question}
        
        状态码:{resp.status_code}
        
        ## 原始返回(JSON)
        
        、、、json
        {resp.text}
        、、、
        
        
        ##解析出的答案
        
        {answer}    
""")    # 将API调用信息写成文件报告

        print("已写入answer.md")

    with open("request.md", "w", encoding="utf-8") as f:

        f.write(f"""
    =====本次响应全部信息=====
    请求身份证:
    本次请求编号:{result["id"]}
    本次请求时间:{result["created"]}
    请求对象:{result["object"]}
    请求模型:{result["model"]}
    后端版本指纹:{result["system_fingerprint"]}
    
    返回内容答案:
    答案:{result["choices"][0]["message"]["content"]}
    返回对象:{result["choices"][0]["message"]["role"]}
    返回原因(排除故障):{result["choices"][0]["finish_reason"]}
    
    用量情况:
    输入用量:{result["usage"]["prompt_tokens"]}
    输出用量:{result["usage"]["completion_tokens"]}
    总用量:{result["usage"]["total_tokens"]}
""")

else:

    print(f"请求失败，原始返回{resp.text}")
