from openai import OpenAI
client = OpenAI(base_url="http://127.0.0.1:8787/v1", api_key="local-dev-key")
resp = client.chat.completions.create(
    model="auto",
    messages=[{"role": "user", "content": "你底层是什么模型?"}]
)
print(resp.choices[0].message.content)


