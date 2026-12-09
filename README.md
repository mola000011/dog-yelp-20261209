# A Dog's One-Line Yelp Review

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![rank](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/mola000011/dog-yelp-20261209/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![reward](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/mola000011/dog-yelp-20261209/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)

A one-star Yelp review of the closed bathroom door, written by the dog
locked outside it — loyal customer, rescue worker, alleged criminal.

> One star: the closed bathroom door. I can smell my human, hear my human, and scratch politely, yet management calls my rescue attempt a privacy violation.

The line is 154 characters (limit: 200). The evidence is all dog logic:
smell confirms the human is in there, hearing confirms it again, and a
polite scratch is the correct rescue protocol. Management disagrees.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`, then reads it back and
fails loudly if the contents differ by even one character.
Standard library only; no dependencies, no network.
