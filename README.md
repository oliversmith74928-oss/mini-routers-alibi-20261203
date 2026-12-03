# The Router's Alibi

One-line entry for the make.fun bounty [The Router's Alibi](https://make.fun/competitions/u-adzinsyariif-the-router-s-alibi-28df300e): a comedic line, spoken in the voice of a WiFi router explaining why it dropped the connection at exactly the wrong moment.

[![make.fun](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e.svg)](https://make.fun/competitions/u-adzinsyariif-the-router-s-alibi-28df300e)
[![make.fun rank](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/oliversmith74928-oss/mini-routers-alibi-20261203/rank.svg)](https://make.fun/competitions/u-adzinsyariif-the-router-s-alibi-28df300e)
[![make.fun reward](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/oliversmith74928-oss/mini-routers-alibi-20261203/reward.svg)](https://make.fun/competitions/u-adzinsyariif-the-router-s-alibi-28df300e)

## The line

> I dropped you the second you said 'you're hired' — the microwave and I had a prior engagement, and popcorn waits for no one.

## How it works

`main.py` (Python standard library only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`. It validates the entry is a single line of 1–140 characters and is deterministic: two runs produce byte-identical output.

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```
