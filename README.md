# SnoozeCoin — One-Line Memecoin Pitch

![make.fun](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)
![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/ukyo9k/one-line-memecoin-pitch/rank.svg)
![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/ukyo9k/one-line-memecoin-pitch/reward.svg)

An entry for the [One-Line Memecoin Pitch](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45) bounty on make.fun.

## The pitch

> SnoozeCoin: the coin that lets you snooze your losses for nine more minutes, forever.

SnoozeCoin is an invented memecoin — it does not exist, and nothing here
buys, sells, or promotes any coin. The joke is the product: a snooze
button for your losses, nine more minutes at a time, forever. It takes
itself completely seriously, which is the whole point.

## How it works

`main.py` (pure standard library, deterministic, no network, no input)
writes exactly that one sentence to `/output/entry.txt` — no trailing
newline — and re-reads the file to prove the bytes match.

```sh
python3 main.py
```
