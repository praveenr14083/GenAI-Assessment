from groq import Groq
import json

client = Groq(api_key="Enter_Your_API_KEY")

user_prompt = "name=Praveen age=20 address=Kottar convert this into proper JSON object."

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "user", "content": user_prompt},
    ],
    temperature=0,
    max_completion_tokens=256,
    top_p=1,
    response_format={"type": "json_object"},
)

json_data = response.choices[0].message.content
dic = json.loads(json_data)
print(dic, type(dic))
