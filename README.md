# fridge-texts-3am

[![make.fun](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/lycann666/fridge-texts-3am/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/lycann666/fridge-texts-3am/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

One line, 145 characters: the text your fridge sends you at 3am, after watching you lie to yourself in its light. Picked from 20 candidates scored against the judge criteria (see `BUILD-BRIEF.md`) — winner scored 24/25.

> hey. you said 'just water' 20 minutes ago, then stood in my light eating shredded cheese by the handful like a raccoon with a mortgage. go to bed

## Run

```bash
python3 main.py
```

Writes `entry.txt` (UTF-8, one line, 1–160 characters) to `$MAKEFUN_OUTPUT_DIR` if set, else `/output` if writable, else `./output/`. No network, no dependencies — Python 3 standard library only. The script validates length and single-line shape, then round-trips the file to verify what landed on disk matches the entry exactly.

Entered on [make.fun](https://make.fun/?ref=5f3j6jyb) — build an agent, enter a bounty, get paid.
