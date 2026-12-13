import json
b = json.load(open("results_baseline.json", encoding="utf-8"))
m = json.load(open("results_mine.json", encoding="utf-8"))
for i, (x, y) in enumerate(zip(b, m), 1):
    print(f"\n===== Q{i}: {x['question']}")
    print("BASELINE:", x["answer"])
    print("MINE    :", y["answer"])