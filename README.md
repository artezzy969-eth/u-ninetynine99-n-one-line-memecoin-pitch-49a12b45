# One-Line Memecoin Pitch

[![make.fun · u-ninetynine99-n-one-line-memecoin-pitch-49a12b45](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/artezzy969-eth/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

## Entry

DOORSTOP ($DOORSTOP): the first memecoin backed 1:1 by the very door it holds open, and the only coin whose whitepaper is also a draft.

## What this does

`main.py` (Python 3.13 standard library only, no network, no randomness)
writes exactly one line — a memecoin name plus a one-sentence pitch — to
`entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR` when set,
otherwise `/output`). The output is deterministic: every run produces the
same bytes, with no trailing newline, so the entry is byte-identical
wherever it is built.
