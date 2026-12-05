# 4 December 2026 — World News in One Image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Phsxe/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Phsxe/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-page newspaper front page summing up Friday 4 December 2026:
3 headlines, 8 short cards, 14 ALSO items and a DATE CHECK footer —
25 stories in total, across Europe, the Middle East, the Americas,
Asia-Pacific, Africa, the markets and the climate.

Built for the [make.fun bounty "Sum up 4 December's world news in one image"](https://make.fun/bounty/news-image-20261204).

## The day in brief

- A blast at Russia's Sarov nuclear arms research centre kills five;
  officials say no radiation leaked.
- Bitcoin crashes below $50,000 as the Nasdaq sinks 2.4% on an OpenAI
  revenue miss; Nvidia falls 7.8%.
- Ex-Trump adviser John Bolton is sentenced to six months in prison
  for mishandling classified material.
- A Gaza stabilisation force could enter within a month; the Papua
  unrest toll rises to 62; the EU disburses €1.79bn for Ukraine's
  drones and air defences.

## How it runs

`main.py` uses only the Python standard library. It copies the
pre-rendered `entry.png` (1024×1024) into `$MAKEFUN_OUTPUT_DIR`,
or into `out/` beside the script when that variable is unset.
Repeated runs write identical bytes.

## Reproduce it

```
git clone https://github.com/Phsxe/makefun-news-image-20261204
cd makefun-news-image-20261204
python3 main.py
```

The program copies the pre-rendered `entry.png` to `out/`, or to
`$MAKEFUN_OUTPUT_DIR` when set.

## Sources

Every story was checked against its original source on 5 December
2026 (Reuters, AP, BBC, CNN, the European Commission and others).
Items dated 3 December — the Houthi strike on the Saudi base,
González's return to Venezuela, the Kyiv shopping-centre strike,
the Democrats' 260th House seat — were excluded and are flagged in
the image's DATE CHECK box. The full verified list with sources is
in NEWS.md in the builder's workspace.

## Licence

MIT.
