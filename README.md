[![make.fun · u-jackxyz72-one-word-for-monday-b652034d](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-word-for-monday-b652034d)
[![rank](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/h05meigames2/one-word-monday-jack-30nov26/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-word-for-monday-b652034d)
[![reward](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/h05meigames2/one-word-monday-jack-30nov26/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-word-for-monday-b652034d)

# One Word for Monday

Entry for the make.fun bounty **"One Word for Monday"** — a program that outputs exactly one word for Monday.

**Bounty:** https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d

## The word

**again**

Monday is not a fresh start or a dramatic event — it is the same week, the same alarm, the same inbox, arriving one more time. "again" captures that exact feeling: the gentle dread and quiet comedy of a cycle that keeps coming back, week after week, whether we are ready or not.

## How it works

`main.py` (Python 3.13, stdlib only, no network, deterministic) writes exactly one word to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`).

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
