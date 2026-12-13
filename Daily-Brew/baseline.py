
# baseline.py: the naive version.
# Sends the WHOLE knowledge base every time.

import os
import glob
import time
import json

from dotenv import load_dotenv
from groq import Groq

# Load API key from .env
load_dotenv()

# Groq API configuration
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-120b"


def load_kb():
    text = ""

    for path in sorted(glob.glob("kb/*")):
        with open(path, encoding="utf-8") as file:
            text += file.read() + "\n"

    return text


SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew coffee.
Answer ONLY using the knowledge base below. If the answer is not in it, say you are not sure and offer to connect the customer to the support team.
Never give medical advice.

KNOWLEDGE BASE:
{kb}
"""


def call_llm(system, user):
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    )

    return (
        resp.choices[0].message.content,
        resp.usage.prompt_tokens,
        resp.usage.completion_tokens,
    )


def answer(question):
    kb = load_kb()

    start = time.time()

    text, tok_in, tok_out = call_llm(
        SYSTEM_PROMPT.format(kb=kb),
        question
    )

    return {
        "question": question,
        "answer": text,
        "input_tokens": tok_in,
        "output_tokens": tok_out,
        "latency_s": round(time.time() - start, 2)
    }


if __name__ == "__main__":

    with open("eval/questions.txt", encoding="utf-8") as file:
        questions = [
            q.strip()
            for q in file
            if q.strip()
        ]

    results = [answer(q) for q in questions]

    with open(
        "results_baseline.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            results,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("done:", len(results), "questions")
