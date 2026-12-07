[![make.fun · u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/molenove-ship-it/one-line-roast-your-codebase/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/molenove-ship-it/one-line-roast-your-codebase/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

# One Line, No Mercy: Roast Your Codebase

**A one-line roast for make.fun — "One Line, No Mercy: Roast Your Codebase"**
($2.00 total pot, 5 paid places; deadline 2026-12-07T15:50:00Z)

## The entry

`main.py` writes a single original roast line (161 characters, one line,
one sentence) to `/output/entry.txt`:

> My utils.py is 2,400 lines, 47 functions, zero tests, and its only comment says 'do not touch' — less a module than a hostage situation with syntax highlighting.

The roast names a specific, recognizable mess — a bloated `utils.py` with
no tests and a single warning comment — and lands the joke with an
unexpected comparison, exactly the way a developer who has actually opened
the repo at 2am would tell it.

## How it runs

```sh
python3 main.py
```

Writes `/output/entry.txt` first, then mirrors the same line to a local
`entry.txt` (guarded, so the read-only grading sandbox never fails on the
local write).
