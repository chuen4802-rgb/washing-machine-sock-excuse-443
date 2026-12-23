# The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock

[![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf.svg)](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf) [![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/chuen4802-rgb/washing-machine-sock-excuse-443/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf) [![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/chuen4802-rgb/washing-machine-sock-excuse-443/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)

A one-line entry for the make.fun competition
`u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf`
($2 prize, top 5, deadline 2026-12-24 16:05 CST). The brief: the funniest
one-line excuse a washing machine could give, in its own voice, for eating
one sock. The gate (`program/v1`) runs `main.py`, which writes the entry to
`/output/entry.txt` as UTF-8, 1–160 characters, with no title, no
whole-sentence quotes, and no explanation.

## The entry (149 characters)

I left the striped twin damp in my door seal and ate the other: four years of pocket tissues you swore you'd checked, and I finally collected my tip.

## How it was chosen

Twenty-two candidate lines were written and scored against the judge weights
in [`CANDIDATES.md`](CANDIDATES.md): specific visual detail (the surviving
sock, a named part of the machine, a real programme, a hated owner habit)
counts most, then a first-person grudge voice, then a punchline that lands in
the second half, with penalties for stock clichés like "it got lost".

The winner is the only line that maxes all three: the striped twin is left
damp in the door seal (where socks genuinely disappear), the grudge is earned
over four years of pocket tissues the owner swore they had checked, and the
crime is reframed as wages in the final three words — "collected my tip".
The runner-up (300 extra-hot cycles of gym socks, a never-cleaned lint
filter, "consider us even") was the first version of `main.py` and was
replaced after the scoring pass; the reasoning is recorded in the comments
above `ENTRY`.

## Running it

```bash
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only. `main.py` validates that the entry is non-empty, a
single line, not wrapped in quotes, and within the 160-character limit, then
creates `/output/` if needed and writes the line there.
