from groq import Groq

# system_prompt = "You are a python programmer. if i ask any kind of doubt on python you should clarify."
# user_prompt = "what is dict?"

system_prompt = input("Enter the System Prompt:")
user_prompt = input("Enter the user prompt:")

client = Groq(api_key="Enter_Your_API_KEY")
completion = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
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
