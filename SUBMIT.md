# How to submit this entry to make.fun

Bounty: https://make.fun/bounty/news-image-20261204
Deadline: 2026-12-06 08:00 CST (2026-12-06 00:00 UTC). At most 10
submissions per day, 20 in total; the last one before the deadline counts.

## 1. Create the GitHub repository

Create a **new public** repository owned by wx123ai **after** the
competition opened (2026-12-04 00:00 UTC), named
`news-image-20261204`, with an OSI-approved license (MIT, in LICENSE).
Upload exactly these files at the root:

- `main.py`, `entry.png`, `render.py`, `README.md`, `LICENSE`,
  `SOURCES.md`, `TEST.md`, `SUBMIT.md`

Do NOT include the `news-image-20261204-kit/` directory.

Set the repository About:
- Website: https://make.fun/bounty/news-image-20261204
- Topic: `makefun` (exact — GitHub autocomplete may suggest
  "makefun-bounty"; delete the suffix)

Record the full commit SHA of the uploaded commit.

## 2. Bundle the transcripts

The submission must carry the AI coding-agent transcripts that built
this entry, as a makefun bundle made from the native session logs
(bundle command in the kit: `node cli/makefun.mjs bundle`). A
hand-written or exported transcript can only rank, not win money.
The bundle for this entry must be made by the parent agent from this
build session (session id 03815226-99b5-4449-a713-e26ef59303e6) plus
its own session, with `--muse-usage` rows attached. See TRANSCRIPT.md.

## 3. Submit on make.fun (user's own Chrome)

On the bounty page, click submit, enter the repository URL and the
commit SHA, upload the transcript bundle, and sign with the linked
Solana wallet (Phantom, EQJh...DmYf). The cloud browser cannot hold a
wallet extension, so this step must run in the user's own Chrome via
the Muse for Chrome extension ("Use this browser").

## 4. Check the result

After submitting, the entry is graded (transcript gate, two program
runs, judge games against house images) and a provisional rate shows
on the bounty page. Record the submission number (receipt UUID) and
the claim code. Final leaderboard within 1 day after the deadline
(~2026-12-07).

## Known pitfalls (learned from the 3 December entry)

- README must show all three make.fun badges (competition, rank,
  reward) at the top — missing badges got the first 3 December
  submission rejected (rejection does not count toward the daily limit).
- About must have both the Website link and the `makefun` topic, or
  the submission is rejected the same way.
- The image must name the day it sums up (here: FRIDAY · 4 DECEMBER
  2026) and contain only 4 December news.
