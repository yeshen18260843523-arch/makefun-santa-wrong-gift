[![make.fun · u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
[![rank](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/yeshen18260843523-arch/makefun-santa-wrong-gift/rank.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
[![reward](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/yeshen18260843523-arch/makefun-santa-wrong-gift/reward.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)

# Santa's Funniest Excuse for the Wrong Gift

## The entry

> Ho ho ho, sorry kid - the elves sorted gifts by nickname, so 'Little Tank' got your toy truck and you got his size-4X snow boots.

## Why this excuse works

The line opens in Santa's own voice, with the famous laugh and a direct apology to the kid, so there is no doubt about who is talking or what went wrong. The excuse itself blames a very North Pole kind of paperwork problem: the elves sorted the parcels by workshop nickname instead of by name. Nicknames are exactly the sort of informal system a busy toy shop might rely on at 3 a.m. on Christmas Eve, and exactly the sort of system that collapses the moment two children share a cubby label.

The joke lands on the swap. A toy truck is small, cheerful, and clearly meant for a child, while size-4X snow boots are comically, specifically oversized — the reader can picture the kid standing in boots that reach halfway to the knees. Saving the boots for the final words of the sentence keeps the punchline at the end, where it belongs, and the name "Little Tank" quietly explains why those boots are so enormous without needing a second sentence.

## How to run

```bash
python3 main.py
```

The script prints the excuse line and writes it to `/output/entry.txt`, creating the `/output` directory if needed. If `/output` is not writable, it falls back to writing a local `entry.txt` in the current directory instead. Before writing anything, the script checks that the line is a single line of between 1 and 200 characters, as the contest requires.
