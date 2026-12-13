import os
from dotenv import load_dotenv
from groq import Groq

# Load .env file
load_dotenv()

# Get API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("API key not found. Check your .env file.")
else:
    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "user", "content": "Say hello in one line"}
        ]
    )

    print(response.choices[0].message.content)
    print("Token Usage:")
    print("Input:", response.usage.prompt_tokens)
    print("Output:", response.usage.completion_tokens)