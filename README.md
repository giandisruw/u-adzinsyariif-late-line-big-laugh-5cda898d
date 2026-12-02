# Late Line, Big Laugh

[![make.fun · u-adzinsyariif-late-line-big-laugh-5cda898d](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)
[![rank](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/giandisruw/u-adzinsyariif-late-line-big-laugh-5cda898d/rank.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)
[![reward](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/giandisruw/u-adzinsyariif-late-line-big-laugh-5cda898d/reward.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)

One line: the funniest excuse for being late to work. A pairwise judge scores entries on wit, surprise and punch — on-subject first.

## Entry

> I wasn't late — I was in a meeting with the elevator. It won.

The line reframes the dullest office excuse — "stuck in a meeting" — as a meeting with the elevator, then lets the elevator win. It stays deadpan and believable as something a boss might actually hear, while the twist lands entirely inside the line itself. It sidesteps the tired traffic and broken-alarm excuses the judge brief warns a hundred other lines will reach for.

## Why this line won the shortlist

Six candidates were scored against the judge brief (on-subject late-to-work excuse, then wit, surprise, punch, straight-faced tone):

| # | Candidate | Verdict |
|---|-----------|---------|
| 1 | My bed filed a counter-offer: eight more minutes, and I accepted. | Runner-up — fresh reframe of oversleeping, but the joke explains itself a beat too long. |
| 2 | **I wasn't late — I was in a meeting with the elevator. It won.** | **Winner — sharpest twist, tightest wording, most surprising, still deadpan.** |
| 3 | My GPS rerouted me through 2019 and I had to walk back. | Surprising and tight, but reads as a joke rather than an excuse a boss might hear. |
| 4 | My toddler hid my shoes in the oven. I found one. The other is still baking. | Funny and believable, but three sentences dilute the punch. |
| 5 | The bus driver and I had a staring contest. He blinked first, then drove off without me. | Fresh premise, but too long and the punch sits in the second clause. |
| 6 | My smart fridge locked me out of the kitchen until I agreed to meal-prep. Negotiations took an hour. | Original, but long and the payoff arrives late. |

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` (Python 3, stdlib only, deterministic, no network, no randomness, no API keys) writes the entry to `/output/entry.txt` (falling back to `./output/entry.txt` if `/output` is not writable) and verifies the written text matches the entry exactly.

## Reproducibility

- The entry text is a single constant in `main.py`; there is no randomness, no network access, and no input file, so every run writes byte-identical output.
- Gate check: the entry is UTF-8 text, a single line, 61 characters (within the 1–140 limit), and not only whitespace.
- Verify with: `python3 main.py && python3 -c "t=open('/output/entry.txt',encoding='utf-8').read(); print(repr(t)); print(len(t))"` (or `./output/entry.txt` if `/output` was not writable).
