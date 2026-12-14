### Part A – Product Page

Part A involves building and debugging a product page.

**Project folder:** `product-page/`

**Files:**
- `index.html` – Product page HTML structure.
- `style.css` – Styling and layout.
- `app.js` – JavaScript functionality and product-page logic.
- `product1.json` – Product data.
- `product2.json` – Product data.
- `offer.json` – Offer information.

**Important development considerations:**
- Ensure the product page renders correctly.
- Check browser console errors using F12.
- Verify JavaScript functionality.
- Handle product data and API requests correctly.
- Test the page in the browser after making changes.



### Part B – Brew Buddy

Brew Buddy is a customer-support assistant for a fictional coffee brand called "Daily Brew".

**Goal:** Reduce chatbot cost and latency using knowledge-base retrieval and a smaller model while measuring answer quality honestly and reporting any trade-offs.

**Project folder:** Main project folder.

**Files and folders:**

- `kb/` – Contains 15 knowledge-base entries.
  - `kb-001.txt` to `kb-005.txt` – Provided entries.
  - `kb-006.txt` to `kb-015.txt` – My authored entries.
- `eval/` – Contains evaluation files.
  - `questions.txt` – 15 test questions.
  - `expected.md` – Expected answer guidelines.
- `make_kb.py` – Creates the 10 additional knowledge-base entries.
- `baseline.py` – Sends the entire knowledge base with every request using `openai/gpt-oss-120b`.
- `mine.py` – Uses top-3 keyword-based retrieval and `openai/gpt-oss-20b`.
- `compare.py` – Calculates average input tokens, output tokens, estimated cost per 1,000 questions, latency, and good answers.
- `show.py` – Displays baseline and optimized answers side by side for manual evaluation.
- `results_baseline.json` – Stores baseline chatbot results.
- `results_mine.json` – Stores optimized chatbot results.

**Important development considerations:**

- Answer only using the provided knowledge base.
- Never provide medical advice.
- If information is missing from the knowledge base, say that you are not sure and offer support assistance.
- Keep answers short, friendly, and accurate.
- Reply in the same language as the customer.
- Use relevant knowledge-base entries to answer questions.
- Evaluate all 15 test questions against `expected.md`.
- Compare baseline and optimized versions honestly.
- Keep Groq model pricing in `compare.py` updated using official pricing documentation and record the verification date.

**How to run:**

Install dependencies:

```bash
pip install groq python-dotenv
```

Run the scripts:

```bash
python make_kb.py
python baseline.py
python mine.py
python compare.py
python show.py
```

**API Key Security:**

- Store the actual Groq API key in `.env`.
- Never commit `.env` or expose API keys.
- Keep `.env.example` with a placeholder value.
- Ensure `.env` is included in `.gitignore`.

**Current Evaluation Results:**

| Metric | Baseline | Optimized |
|---|---:|---:|
| Average Input Tokens | 823 | 453 |
| Average Output Tokens | 155 | 128 |
| Cost per 1,000 Questions | Rs 34.34 | Rs 11.10 |
| Average Latency | 1.36 seconds | 3.99 seconds |
| Good Answers | 12/15 | 10/15 |

**Observation:** The optimized version reduces token usage, estimated cost, and latency. However, answer quality is currently lower than the baseline, and this trade-off is reported honestly.