# A Dog's One-Line Yelp Review

[![make.fun · u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![rank](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/AuruumAshcroft/mf-dog-yelp/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![reward](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/AuruumAshcroft/mf-dog-yelp/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)

## The entry

> The vacuum ate my favorite ball, screams like a goose, and never shares a single crumb — one star, only because zero isn't a rating.

A Yelp review written by a dog about the vacuum cleaner: it thinks like a
dog (favorite ball, crumbs, the vacuum's scream), and the star rating is
itself the joke — one star only because zero isn't a rating. The ending
re-frames the whole complaint: the dog isn't even angry enough to give a
fair score, it just wants a zero that doesn't exist.

## Build

```sh
python3 main.py
```

Validates the entry (1–200 characters, single line, not whitespace-only),
writes it to `/output/entry.txt`, re-reads the file and verifies the bytes
match, then prints a short build summary. Standard library only.
