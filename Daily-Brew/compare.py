
import json

# Groq price per 1M tokens in USD
PRICES = {
    "baseline": {"in": 0.33, "out": 0.71},
    "mine":     {"in": 0.17, "out": 0.36},
}

USD_TO_INR = 90

# Manually evaluated correct answers out of 15
GOOD_ANSWERS = {
    "baseline": 12,
    "mine": 10,
}

def summarize(name, path):
    with open(path, encoding="utf-8") as file:
        data = json.load(file)

    n = len(data)

    if n == 0:
        print(name, ": No results found")
        return

    avg_in = sum(d["input_tokens"] for d in data) / n
    avg_out = sum(d["output_tokens"] for d in data) / n
    avg_lat = sum(d["latency_s"] for d in data) / n

    p = PRICES[name]

    cost_one = (
        avg_in * p["in"] + avg_out * p["out"]
    ) / 1_000_000 * USD_TO_INR

    cost_1000 = cost_one * 1000

    print(f"\n{name.upper()}")
    print(f"Average Input Tokens: {avg_in:.0f}")
    print(f"Average Output Tokens: {avg_out:.0f}")
    print(f"Cost per 1,000 Questions: Rs {cost_1000:.2f}")
    print(f"Average Latency: {avg_lat:.2f}s")
    print(f"Good Answers: {GOOD_ANSWERS[name]}/{n}")


summarize("baseline", "results_baseline.json")
summarize("mine", "results_mine.json")
