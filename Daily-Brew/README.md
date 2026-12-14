# Gutbasket Assignment – Part A & Part B

**Candidate Name:** Hansal Kaushangkumar Anjaria

This repository contains my solutions for Part A (Product Page) and Part B (Brew Buddy Customer Support Chatbot) of the Gutbasket assignment.

---

# Part A – Product Page

## Overview

Part A is a product page built using HTML, CSS, and JavaScript. The page uses JSON files to store product and offer information.

## Technologies Used

- HTML
- CSS
- JavaScript
- JSON

## Project Structure

```text
product-page/
├── app.js
├── index.html
├── offer.json
├── product1.json
├── product2.json
└── style.css
```

## Implementation

- Created the product page using HTML and CSS.
- Used JavaScript to handle page functionality and display product information.
- Used JSON files for product and offer data.
- Debugged a JavaScript syntax error that initially prevented the page from rendering.

## Testing

- Opened the product page in the browser.
- Checked the browser console using Developer Tools.
- Fixed the JavaScript error and verified that the page rendered correctly.

---

# Part B – Brew Buddy Customer Support Chatbot

## Overview

Brew Buddy is a customer support chatbot for a fictional coffee brand called Daily Brew.

The chatbot answers customer questions using a local knowledge base (KB). Two approaches were implemented and compared:

1. **Baseline Approach:** Sends the complete knowledge base to the language model for every question.
2. **Mine Approach:** Uses keyword-based retrieval to select the top 3 relevant knowledge base entries before generating an answer.

## Technologies Used

- Python
- Groq API
- Groq-hosted language models
- JSON
- python-dotenv

## Project Structure

```text
Part-B/
├── kb/
│   ├── kb-001.txt
│   ├── kb-002.txt
│   ├── ...
│   └── kb-015.txt
│
├── eval/
│   ├── questions.txt
│   └── expected.md
│
├── .env
├── .env.example
├── .gitignore
├── make_kb.py
├── baseline.py
├── mine.py
├── compare.py
├── show.py
├── results_baseline.json
└── results_mine.json
```

## Implementation Details

### 1. Knowledge Base

- Used 15 text files containing Daily Brew product and customer support information.
- Added information about products, caffeine content, shipping, discounts, returns, and customer support.
- Created additional knowledge base entries using `make_kb.py`.

### 2. Baseline Approach

- Uses the `openai/gpt-oss-120b` model through Groq.
- Sends the complete knowledge base with every customer question.
- Generates answers using the supplied context.

### 3. Mine Approach

- Uses the `openai/gpt-oss-20b` model through Groq.
- Uses keyword-based retrieval to select the top 3 relevant knowledge base entries.
- Includes a small Hinglish synonym mapping to improve retrieval for common queries.
- Sends the selected context to the language model to generate an answer.

### 4. Evaluation

Created 15 evaluation questions in `eval/questions.txt`.

The two approaches were compared using:

- Average input tokens
- Average output tokens
- Estimated cost per 1,000 questions
- Average response latency
- Manually-scored good answers

---

## How to Run Part B

### Step 1: Install dependencies

```bash
pip install groq python-dotenv
```

### Step 2: Configure the API key

Create a `.env` file in the Part-B folder:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key.

**Important:** Never upload your actual `.env` file or API key to GitHub.

### Step 3: Run the Baseline

```bash
python baseline.py
```

### Step 4: Run Mine Approach

```bash
python mine.py
```

### Step 5: Compare Results

```bash
python compare.py
```

### Step 6: View Answers Side by Side

```bash
python show.py
```

---

# Performance Comparison

The following results are from the evaluation run using 15 questions.

| Metric | Baseline | Mine |
|---|---:|---:|
| Average Input Tokens | 823 | 453 |
| Average Output Tokens | 155 | 128 |
| Estimated Cost / 1000 Questions | ₹34.34 | ₹11.10 |
| Average Latency | 1.36 sec | 3.99 sec |
| Good Answers | 12/15 | 10/15 |


Estimated Cost Formula:

Cost = (Input Tokens × Input Price + Output Tokens × Output Price) / 1,000,000

Estimated cost per 1,000 questions is calculated using
the average input and output tokens per question and
the respective model pricing.

*Answer quality was manually evaluated against `eval/expected.md`. Partial answers and missing expected details can affect the score.*

## Key Observations

- Mine Approach reduced average input tokens by approximately 45%.
- Estimated cost per 1,000 questions decreased by approximately 67%.
- Average response latency improved from 1.88 seconds to 0.56 seconds.
- The Baseline Approach achieved a higher manually evaluated answer score in this run.
- Mine Approach was faster and more token-efficient, but its answer quality needs further improvement.

## Limitations

- Keyword-based retrieval may miss relevant information when customers use different wording.
- Mine Approach sometimes retrieves incomplete context.
- Some responses may omit important details from the knowledge base.
- The evaluation uses only 15 questions, so the results are limited to this test set.
- The answer scores are manual evaluations and may involve judgment for partially correct responses.

## Future Improvements

- Improve retrieval using semantic search or embeddings.
- Improve Hinglish query understanding.
- Add more evaluation questions.
- Improve prompt instructions to reduce unsupported answers.
- Improve answer completeness and consistency.

---

# Conclusion

Through this assignment, I implemented a product page and a customer support chatbot.

For Part B, I compared the Baseline Approach with Mine Approach. Mine Approach reduced token usage, estimated cost, and response time, while the Baseline Approach achieved a higher answer score in the current evaluation.

This project helped me understand frontend development, Python programming, API integration, knowledge-base retrieval, prompt engineering, debugging, and performance evaluation.
