from groq import Groq

client = Groq(api_key="Enter_Your_API_KEY")

promptes = []
while True:
    user_prompt = input("Enter the prompt:")
    if user_prompt == "exit":
        break
    else:
        promptes.append(user_prompt)

print(promptes)

for prompt in promptes:
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt},
        ],
        temperature=1,
        max_completion_tokens=1024,
        top_p=1,
        stream=True,
        stop=None,
    )
    for chunk in completion:
        print(chunk.choices[0].delta.content or "", end="")
