from groq import Groq


client = Groq(api_key="Enter_Your_API_KEY")

user_prompt = input("Enter your prompt:")
res_format = input("Do you want text, JSON, or bullet points?")


completion = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "user", "content": f"{user_prompt}. i want {res_format} format."}
    ],
    temperature=1,
    max_completion_tokens=8192,
    top_p=1,
    reasoning_effort="medium",
    stream=True,
    stop=None,
)

for chunk in completion:
    print(chunk.choices[0].delta.content or "", end="")
