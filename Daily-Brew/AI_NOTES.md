# AI Notes – Gutbasket Assignment

## AI Tool Used

## AI Tools Used

- Claude (Anthropic)
- ChatGPT (OpenAI)


# Part A – Product Page

## 1. Broken app.js and Incorrect First Diagnosis

The product page was initially blank.

The AI first suggested that `app.js` might be empty. However, the server log showed that `app.js` was loading, but no JSON request was being made.

I opened the browser console using F12 and found this error:

`SyntaxError: Unexpected token '<' at app.js:23`

I identified the JavaScript syntax issue and replaced the file with a version that did not use nested template strings.

After replacing the file, the product page rendered successfully.

**My learning:** I checked the browser console and server logs instead of blindly following the AI's first diagnosis.

# Part B – Brew Buddy

## Project Overview

Brew Buddy is a customer-support assistant for a fictional coffee brand called Daily Brew.

The goal was to reduce chatbot cost and latency using knowledge-base retrieval and a smaller model while measuring answer quality honestly.

## Places Where the AI Got Things Wrong or Provided Sub-optimal Suggestions

### 1. Wrong Small-Model Name

The AI suggested `llama-3.1-8b-instant`.

When I ran `mine.py`, Groq returned a `404 model_not_found` error.

I checked Groq's model documentation and switched to `openai/gpt-oss-20b`, which worked successfully.

### 2. Incorrect Estimated Model Prices

The AI initially suggested estimated prices in `compare.py`:

- GPT-OSS-120B: $0.15 input / $0.60 output per million tokens.
- GPT-OSS-20B: $0.075 input / $0.30 output per million tokens.

I checked Groq's pricing documentation myself and updated the prices:

- GPT-OSS-120B: $0.33 input / $0.71 output per million tokens.
- GPT-OSS-20B: $0.17 input / $0.36 output per million tokens.

I also updated the USD-to-INR estimate and recorded the pricing date in the code comments.

### 3. Unfair Prompt Comparison

The optimized version (`mine.py`) initially had an additional instruction to reply in the same language as the customer. The baseline version did not have this instruction.

While checking questions Q8 and Q9, I noticed that the baseline answered Hinglish questions using Devanagari script.

I documented this as a limitation in the comparison instead of hiding the difference.

### 4. Incorrect Claim About My Code

The AI said that my `SYSTEM_PROMPT` in `mine.py` had an extra quotation mark.

I checked the actual file in VS Code. It contained exactly three quotation marks, so my code was correct. The AI had misread a blurry screenshot.

### 5. Strictness of Answer Evaluation

During answer evaluation, I noticed that some answers needed stricter checking against `eval/expected.md`.

For example, Q4 required the expected delivery-time information, and Q6 required a clear response to an off-topic question.

I reviewed the answers against the expected guidelines and used manual scoring. I kept the final scores consistent with the final evaluation results.

## One Decision I Made Against the AI's Suggestion

After questions Q1–Q5 were scored, the AI moved ahead and suggested completing all the Part A code.

I decided to stop and finish Part B first.

I completed the evaluation of all 15 questions, checked the actual Groq model prices, and worked on the comparison results before moving to Part A.

My reason was that Part B was mandatory and honest measurement was important. Using incorrect prices would have made the cost comparison misleading.

## Final Part B Results

| Metric | Baseline | Optimized |
|---|---:|---:|
| Average Input Tokens | 823 | 453 |
| Average Output Tokens | 148 | 130 |
| Cost per 1,000 Questions | Rs 33.90 | Rs 11.16 |
| Average Latency | 1.88 seconds | 0.56 seconds |
| Good Answers | 12/15 | 10/15 |

**Observation:** The optimized version reduced token usage, estimated cost, and response latency. However, its manually evaluated answer quality was lower than the baseline. This trade-off is reported honestly.

## My Role and Responsibility

I used AI suggestions as assistance, not as unquestioned answers.

I personally:
- Ran the code and checked errors.
- Verified model pricing.
- Checked the generated chatbot responses.
- Reviewed the product page issue using browser developer tools.
- Compared baseline and optimized results.
- Made the final implementation and evaluation decisions.

AI helped with coding and debugging, but I checked the actual outputs before accepting changes.
