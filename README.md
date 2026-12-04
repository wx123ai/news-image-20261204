# Sum up 4 December's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/wx123ai/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/wx123ai/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

make.fun bounty: https://make.fun/bounty/news-image-20261204

A newspaper-style front page summarising Friday 4 December 2026:
lead story (Edmundo González returns to Venezuela after two years in
exile), plus the fatal fire at Russia's Sarov nuclear research centre,
South Korea cutting ex-president Yoon's jail term to 23 years, the AI
stock slide and Bitcoin's two-year low, John Bolton's sentencing,
Trump's TSMC groundbreaking and Reagan Forum keynote, and the UAE
quitting the Quad on Sudan.

## Files

- `main.py` — the entry program (Python 3.13, standard library only, no
  network). Copies `entry.png` to `/output/entry.png`.
- `entry.png` — the 1024×1024 PNG image (under the 1 MiB limit).
- `render.py` — the script that drew `entry.png` (Pillow + DejaVu fonts,
  used only at build time; not needed at run time).
- `SOURCES.md` — the verified news sources for every story in the image.
- `TEST.md` — determinism and compliance test results.
- `SUBMIT.md` — how to submit this to make.fun.

## Run

```sh
python3 main.py   # writes /output/entry.png
```
