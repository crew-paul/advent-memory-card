# Advent Memory Card

A tiny agent that asks 0GM-2.0 what it remembers — and quotes your own
words back. Built for Advent of 0G, Door VII (The Sleigh Launch).

All week the agent learned things in earlier sessions (a Christmas wish,
what I'm building, gift ideas for family). This app asks the Door IV
question one more time, in a fresh session with no history, and turns
the answer into a Memory Card.

## Run it

```bash
export ZG_API_KEY=...   # your pc.0g.ai key
python3 ask_memory.py "What was my Christmas wish? Quote my words."
```

It calls `https://router-api.0g.ai/v1/chat/completions` with model
`0gm-2.0` and the campaign header `X-0G-Source-Id: advent-of-0g`, then
writes `memory-card.html` with the question, the quoted answer, and the
date the words were first said.

## Memory Card — 2026-12-30

- **Asked:** What was my Christmas wish? Quote my words.
- **It answered:** "This Christmas I wish for a quiet mechanical keyboard"
- **Date it quoted:** 2026-12-26

No history was sent with the question. The memory came from the account.
