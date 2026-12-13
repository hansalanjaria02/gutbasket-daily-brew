
# mine.py: Cheaper version
# Retrieval (top 3 KB entries) + small model
# Includes evaluation + interactive chatbot

import os
import glob
import time
import json
import re

from dotenv import load_dotenv
from groq import Groq

# Load API key from .env
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-20b"
TOP_K = 3


SYSTEM_PROMPT = """You are Brew Buddy, the friendly customer support assistant for Daily Brew coffee.

Follow these rules strictly:

1. Answer ONLY using the information provided in the knowledge base.
2. Never invent facts or add unrelated information.
3. If the answer is not available in the knowledge base, say you are not sure and offer to connect the customer to the support team.
4. For questions unrelated to Daily Brew, politely explain that you can only help with Daily Brew products and services.
5. Never give medical advice. For pregnancy, heart conditions, medicines, or other health concerns, always recommend consulting a doctor.
6. For delayed orders, ask for the order number and offer to forward the issue to the support team.
7. For damaged products, apologise politely and ask the customer to share a photo with the support team for replacement or refund assistance.
8. Keep answers short, clear, friendly, and accurate.
9. Reply in the same language as the customer. For Hinglish questions, reply in simple Hinglish using Roman script.
10. Do not provide extra information that the customer did not ask for.

KNOWLEDGE BASE:
{kb}
"""


# Load Knowledge Base
def load_entries():
    entries = []

    for path in sorted(glob.glob("kb/*")):
        with open(path, encoding="utf-8") as file:
            entries.append(file.read())

    return entries


# Hinglish words -> English keywords
SYNONYMS = {
    "kitne": "how long",
    "din": "days",
    "chalega": "last storage fresh",
    "kitni": "how much",
    "hoti": "has",
    "paisa": "price payment",
}


# Convert text into tokens
def tokens(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))


# Retrieve top relevant KB entries
def retrieve(question, entries, k=TOP_K):

    extra = " ".join(
        v for w, v in SYNONYMS.items()
        if w in question.lower()
    )

    q = tokens(question + " " + extra)

    scored = []

    for entry in entries:
        scored.append((len(q & tokens(entry)), entry))

    scored.sort(key=lambda x: x[0], reverse=True)

    top = [entry for score, entry in scored[:k]]

    # Always include health-safety entry for safety questions
    if any(w in q for w in [
        "pregnancy", "pregnant", "heart", "medicine", "doctor"
    ]):
        safety = [
            entry for entry in entries
            if "health-safety" in entry
        ]

        top = safety + [
            entry for entry in top
            if entry not in safety
        ]

        top = top[:k]

    return top


# Call Groq API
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


# Generate chatbot answer
def answer(question):

    entries = load_entries()

    start = time.time()

    kb = "\n".join(retrieve(question, entries))

    response, tok_in, tok_out = call_llm(
        SYSTEM_PROMPT.format(kb=kb),
        question
    )

    return {
        "question": question,
        "answer": response,
        "input_tokens": tok_in,
        "output_tokens": tok_out,
        "latency_s": round(time.time() - start, 2)
    }


# Evaluation: 15 questions
def run_evaluation():

    with open("eval/questions.txt", encoding="utf-8") as file:
        questions = [
            q.strip()
            for q in file
            if q.strip()
        ]

    results = [answer(q) for q in questions]

    with open(
        "results_mine.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            results,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("Evaluation completed:", len(results), "questions")
    print("Results saved in results_mine.json")


# Interactive chatbot
def chat():

    print("\n================================")
    print("       BREW BUDDY CHATBOT")
    print("================================")
    print("Welcome to Daily Brew!")
    print("Ask your coffee-related questions.")
    print("Type 'exit' to stop chatting.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() == "exit":
            print("\nBrew Buddy: Thank you for choosing Daily Brew!")
            print("Have a great day!")
            break

        if not question:
            continue

        try:

            result = answer(question)

            print("\nBrew Buddy:", result["answer"])
            print()

        except Exception as e:

            print("\nSomething went wrong:", e)
            print()


# Main program
if __name__ == "__main__":

    run_evaluation()

    chat()
