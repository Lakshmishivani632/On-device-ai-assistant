import csv
import sys

import ollama

from rag import answer, load_index

index = load_index()
with open("questions.txt", encoding="utf-8-sig") as f:
    rows = [line.strip().split("|", 1) for line in f if "|" in line]

with open(sys.argv[1], "w", newline="", encoding="utf-8-sig") as out:
    w = csv.writer(out)
    w.writerow(["type", "question", "answer", "pages", "seconds", "correct", "made_up"])
    for n, (kind, question) in enumerate(rows, 1):
        text, sources, seconds = answer(question, *index)
        w.writerow([kind, question, text, [p for p, _ in sources], round(seconds, 1), "", ""])
        print(n, "done")

print("Model memory (GB):", round(ollama.ps().models[0].size / 1e9, 2))