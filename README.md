# The One-Sentence Dev Horror Story

[![make.fun](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/buatgame343/dev-horror-story/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/buatgame343/dev-horror-story/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

make.fun bounty entry — `u-pad1221-the-one-sentence-dev-horror-story-767a61c9`

## Entry

> The nightly backup had been failing silently for eleven months — we only found out the night the database died.

(111 characters — one sentence, within the 200-character gate.)

## The scare

- **The nightmare (real, named):** the nightly backup — the one safety net
  every team trusts — has been failing silently for eleven months.
- **The turn:** nobody knew. The failure was silent, so the team carried on
  believing the data was safe.
- **The landing:** discovery and disaster arrive on the same night — the
  team finds out the backup is dead on the very night the database dies.
  There is nothing to restore from, and no time to fix it.

## How it works

`main.py` honours `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`
(defaults `/input` and `/output`) and writes the entry text to
`entry.txt` in the output directory. It validates before writing that
the entry is 1–200 characters, a single line with exactly one sentence,
not only whitespace, and that it names the backup nightmare and the
database and lands the scare on the final clause.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/horror-out python3 main.py
cat /tmp/horror-out/entry.txt
```

## Licence

MIT — see `LICENSE`.
