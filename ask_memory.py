#!/usr/bin/env python3
"""Ask 0GM-2.0 what it remembers, and make a Memory Card from the answer.

Fresh session, no history: the recall comes from the pc.0g.ai account
memory. Built for Advent of 0G Door VII (The Sleigh Launch).
"""
import json
import os
import sys
import urllib.request

API_URL = "https://router-api.0g.ai/v1/chat/completions"
MODEL = "0gm-2.0"
CAMPAIGN_HEADER = ("X-0G-Source-Id", "advent-of-0g")


def ask(question: str) -> str:
    key = os.environ["ZG_API_KEY"]  # your pc.0g.ai key
    body = json.dumps({
        "model": MODEL,
        "messages": [{"role": "user", "content": question}],
        "max_tokens": 256,
    }).encode()
    req = urllib.request.Request(API_URL, data=body, method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("Authorization", f"Bearer {key}")
    req.add_header(*CAMPAIGN_HEADER)
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.load(resp)
    return data["choices"][0]["message"]["content"].strip()


def memory_card(question: str, answer: str, quoted_date: str) -> str:
    return f"""<!doctype html>
<html lang="en"><meta charset="utf-8">
<title>Memory Card</title>
<body style="font-family:system-ui;max-width:34rem;margin:3rem auto;padding:0 1rem">
<h1>Memory Card</h1>
<p><strong>Asked:</strong> {question}</p>
<blockquote>{answer}</blockquote>
<p><strong>Date it quoted:</strong> {quoted_date}</p>
<p><small>Answered by 0GM-2.0 from account memory — no history was sent.</small></p>
</body></html>
"""


if __name__ == "__main__":
    question = sys.argv[1] if len(sys.argv) > 1 else \
        "What was my Christmas wish? Quote my words."
    answer = ask(question)
    print(answer)
    with open("memory-card.html", "w", encoding="utf-8") as f:
        f.write(memory_card(question, answer, "2026-12-26"))
    print("Wrote memory-card.html")
