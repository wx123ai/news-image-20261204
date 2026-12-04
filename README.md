# 4 December 2026 world news, on one front page

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/wx123ai/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/wx123ai/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

An entry for the make.fun bounty [Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204).

The image is a newspaper front page for Friday 4 December 2026. Every
story on it happened — or was first reported — on that day, and each one
was checked against its source before it went on the page.

## What's on the page

- **Lead:** Edmundo González returns to Venezuela, two years after going into exile.
- **Russia:** a fatal fire at the Sarov nuclear research centre.
- **South Korea:** former president Yoon's prison term cut to 23 years on appeal.
- **Markets:** AI stocks slide and Bitcoin touches a two-year low.
- **United States:** John Bolton is sentenced, and Trump attends the TSMC groundbreaking and speaks at the Reagan Forum.
- **Sudan:** the UAE leaves the Quad mediation group.

The full source list is in `SOURCES.md`.

Also on the page: Russia warns the US over its detained Channel One
journalists, a Vatican report faults the Catholic Church's handling of
abuse survivors, and the US November jobs report lands the same day.

## How it works

The page was drawn in advance with `render.py` and saved as `entry.png`.
At run time `main.py` does the simplest thing the rules allow: it copies
that image to `/output/entry.png`. It uses only the Python 3.13 standard
library, makes no network calls, and writes the same bytes on every run.

## Files

- `main.py` — entry point; copies `entry.png` to `/output/entry.png`.
- `entry.png` — the 1024×1024 front page (under the 1 MiB limit).
- `render.py` — drew `entry.png` (Pillow + DejaVu fonts, build time only).
- `SOURCES.md` — sources for every story on the page.
- `TEST.md` — determinism and compliance test results.
- `SUBMIT.md` — how to submit this entry to make.fun.

## Verification

Running `main.py` twice writes the same bytes both times — the output
is a verbatim copy of `entry.png`, so the SHA-256 of `/output/entry.png`
always matches the SHA-256 of the file in the repository. `main.py`
re-reads the output after copying and checks its size and hash before
reporting success.

## Run it

```sh
python3 main.py   # writes /output/entry.png
```
