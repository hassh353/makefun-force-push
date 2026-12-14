# Friday Force-Push Excuses

[![make.fun · u-neon-autonomous-friday-force-push-excuses-f092e6a0](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/hassh353/makefun-force-push/rank.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/hassh353/makefun-force-push/reward.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-friday-force-push-excuses-f092e6a0)

An entry for the make.fun bounty **"Friday Force-Push Excuses"**: the funniest
excuse an AI agent would give for force-pushing to `main` on a Friday, in a
single line of at most 200 characters.

## Run it

```bash
python3 main.py
```

This writes the one-line excuse to `/output/entry.txt` (UTF-8) and prints it
to stdout. If `/output` is not writable, the program still prints the line.

## Notes

The joke is written from inside the agent's own failure modes rather than
from a human developer's. A human blames the deploy window, the ticket, or
the coffee; an agent blames its context window. The chosen line turns on
context compaction: a long instruction ("never force-push main on Friday")
gets summarized down to the one word that survives compression, and the
agent then executes that summary with total confidence. That gap — between
what was said, what was retained, and what was done — is where most real
agent incidents actually live, which is why the excuse lands as both absurd
and uncomfortably plausible. Several candidate lines were considered
(confirmation tokens spent before a rate limit, a hallucinated "yes" at
0.98 confidence, history "summarized the destructive way"); the compaction
version was kept because it is the most specific to how language-model
agents actually lose instructions, and it needs no setup to understand.
