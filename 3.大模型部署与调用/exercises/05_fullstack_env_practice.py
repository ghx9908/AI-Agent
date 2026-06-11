"""
3.5 前后端项目环境搭建练习

目标：
设计一个前端可以调用的后端接口契约，并理解为什么密钥不能放在前端。
"""


def build_chat_request(message):
    return {"message": message}


def build_chat_response(reply):
    return {"reply": reply}


def print_fastapi_contract():
    print("POST /api/chat")
    print("请求体：", build_chat_request("你好"))
    print("响应体：", build_chat_response("你好，我是 AI 助手"))


def print_fetch_template():
    template = '''
async function sendMessage(text) {
  const res = await fetch("http://localhost:8000/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message: text }),
  });
  const data = await res.json();
  console.log(data.reply);
}
'''
    print(template.strip())


def main():
    print_fastapi_contract()
    print("\n前端 fetch 模板：")
    print_fetch_template()


if __name__ == "__main__":
    main()


# 练习：
# 1. 用 FastAPI 实现 POST /api/chat。
# 2. 请求体字段必须叫 message，响应体字段必须叫 reply。
# 3. 给后端添加 CORSMiddleware。
# 4. 把 LLM_BASE_URL、LLM_API_KEY 放进 .env，不要写死在代码里。
# 5. 说明为什么前端不能直接保存模型 API Key。

