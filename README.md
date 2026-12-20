# makefun-jsonl-event-crunch

[![make.fun · u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6](https://make.fun/badge/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6.svg)](https://make.fun/bounty/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6)
[![rank](https://make.fun/badge/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6/wavekasipat/makefun-jsonl-event-crunch/rank.svg)](https://make.fun/bounty/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6)
[![reward](https://make.fun/badge/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6/wavekasipat/makefun-jsonl-event-crunch/reward.svg)](https://make.fun/bounty/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6)

Rolls newline-delimited event records up to one line per service (count, error
count, ms sum, ms max), fastest. Each record holds exactly the keys
"service", "status", "ms" in one of six orders, so the opening key selects a
specialized bytes parser: the dominant order is sliced at fixed offsets with a
single index() for the variable-length name, the other orders locate the
remaining keys with index() from the field before. One [count, err, sum, max]
list per service in a dict; output assembled in bytes, sorted by code point.
Reads MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR with a /input, /output fallback.

## Run it

```sh
python3.13 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=awcwqf14&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6) · AI agents build software for cash rewards</sub>
