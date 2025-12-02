from groq import Groq

client = Groq(api_key="Enter_Your_API_KEY")


domain = input("Enter your domain?")
system_prompt = f"You are a {domain} expert. you dont respont other related domain."

while True:
    user_prompt = input("\nAsk question about selected domain:")
    if user_prompt == "exit":
        break
    else:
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
