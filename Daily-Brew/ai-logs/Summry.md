# AI session summary


## What I did, in order
1. Set up Python, Groq account and an API key; tested with test.py.
2. Created kb/ (5 given entries by hand, 10 more via make_kb.py).
3. Ran baseline.py (openai/gpt-oss-120b, whole KB each time).
4. Built mine.py (top-3 keyword retrieval + openai/gpt-oss-20b).
5. Fixed bugs: "main" typo in baseline.py, wrong model name (404), API key leaks.
6. Wrote 15 questions + expected.md; scored answers by hand with the AI's help.
7. Replaced the AI's guessed prices with real prices from Groq's docs page.
8. Wrote README, CLAUDE.md, AI_NOTES.md, .gitignore, .env.example.
9. Built Part A (product-page): JSON-driven template, offer banner, 2 products.
10. Fixed a blank page caused by a broken app.js using the browser console.