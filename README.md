# makefun-news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/alfeindumalang/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/alfeindumalang/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One newspaper page summarising 4 December 2026's world news in a single image: Kyiv mourns on the third day of Russian strikes (33 killed, 124 wounded across Ukraine, 10 in Kyiv; a day of mourning on 4 December), plus Kim's return from China, the strongest El Niño on record (WMO), a storm flooding 20,000 tents in Gaza, and the UN warning of 'flashing red' hunger in the Horn of Africa — with a briefs band covering the day's other headlines.

## Run it

```sh
python3 main.py
```

The program is standard library only: it copies `assets/entry.png` (1024×1024 PNG) to `/output/entry.png` and verifies the copy by sha256. No Pillow, no fonts, no network, no clock, no randomness — every run writes exactly the same bytes. The DejaVu fonts in `fonts/` are bundled for the local drawing tool only.

## Verification

```sh
python3 main.py --verify-only
```

Checks the sha256 of `assets/entry.png` (0bacc0c79ff73d02e44125c4bd7d4faa02e049ee7ed30d69f59d71fcf5e254c9, 129765 bytes, 1024x1024) without writing output.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
