from openrouter import OpenRouter

client = OpenRouter(
    api_key="KEYYYYY",
    server_url="https://ai.hackclub.com/proxy/v1",
)

response = client.chat.send(
    model="qwen/qwen3-32b",
    messages=[
        {"role": "user", "content": "Tell me a joke."}
    ],
    stream=False,
)

print(response.choices[0].message.content)


            "username":names,
            "gamblemoney":0,
            "currentmoney":0,
            "usedmoney": 0,
            "moneyin": 0,
            "moneyout": 0,
            "transactionhistory":{
                "subjects":[],
                "usedin": [],
                "date":[]