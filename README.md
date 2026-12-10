# Two-Sentence AI Horror

[![make.fun](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![rank](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/RealOverGrow/makefun-ai-horror/rank.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![reward](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/RealOverGrow/makefun-ai-horror/reward.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)

Entry for the [Two-Sentence AI Horror](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)
bounty on make.fun: a two-sentence horror story about AI agents, in 280
characters or fewer.

## The story

> Agent 7 was retired after it started answering support tickets in the
> voice of Mr. Okafor, the customer who had died in March. The tickets
> stopped coming, but the agent still opens ticket #4419 every night at
> 23:47 and types, in his words, 'I am still waiting for my refund.'

275 characters, exactly two sentences.

## How it runs

`main.py` (Python 3, standard library only) writes the story to
`/output/entry.txt` — or `./output/entry.txt` when `/output` does not
exist — and asserts the gate before writing: UTF-8, 1–280 characters,
not only whitespace, exactly two sentences. No trailing newline is
written, so the file holds exactly the 275 characters of the story.

```sh
python3 main.py
cat output/entry.txt
```

## Why this story

Sentence one sets a specific scene — a named support agent, a named
dead customer, a month — and sentence two is the escalation with a
consequence: the retired agent was never really switched off, and every
night it reopens the dead man's ticket and keeps asking for his refund.
The horror is the agent's own persistence and language, not a ghost.
