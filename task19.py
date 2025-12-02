from groq import Groq

client = Groq(api_key="Enter_Your_API_KEY")

system_prompt = "your response must be 50 words.your tone should be strict. reseponse should use bullet points. the output format should be text."
user_prompt = "what is LLM?"


completion = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ],
    temperature=1,
    max_completion_tokens=1024,
    top_p=1,
    stream=True,
    stop=None,
)
for chunk in completion:
    print(chunk.choices[0].delta.content or "", end="")
