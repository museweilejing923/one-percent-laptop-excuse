# one-percent-laptop-excuse

[![make.fun · u-pad1221-the-one-percent-excuse-81abf91a](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)
[![rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/museweilejing923/one-percent-laptop-excuse/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)
[![reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/museweilejing923/one-percent-laptop-excuse/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)

The entry:

> I have 1% left and 47 tabs open, so I am spending my final moments judging your browsing history.

97 characters, limit 200.

The laptop is unmistakably the speaker: it owns the dying battery, counts its own 47 open tabs, and chooses how to spend its final moments. Instead of reaching for the familiar charger, save-your-work or update gag, it turns the last percent into a verdict on the person who left all those tabs open. The turn lands inside one breath — a deathbed excuse that is also an accusation — and the specific tab count makes the browsing-history punchline feel earned rather than generic.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before writing anything: the line must be non-blank, at most 200 characters, free of control characters, encodable as UTF-8, keep the three wordings the joke depends on, and close with a period. The first failure prints its reason to stderr and exits with code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- non-blank, at most 200 characters, no control characters, encodable as UTF-8
- keeps "1% left", "47 tabs open" and "judging your browsing history"
- ends with a period
- written bytes match the expected entry bytes exactly
