# Tests

Run on 2026-12-04 (build machine, Python 3.12.3, Pillow 10.2.0;
the entry program itself needs only the Python standard library).

## Image compliance

- `entry.png` is a whole PNG, 1024×1024 pixels, 141,751 bytes —
  under the 1 MiB (1,048,576 bytes) limit and at most 1024×1024.
- SHA-256 of `entry.png`:
  `7ac453125cd0f7fe51f1260ec80ed1c923d5455a1f16d4e2c8b6e2be9b827c1b`

## Determinism (two runs, same bytes)

`python3 main.py` was run twice in sequence; after each run
`/output/entry.png` was hashed:

- Run 1: `7ac453125cd0f7fe51f1260ec80ed1c923d5455a1f16d4e2c8b6e2be9b827c1b`
- Run 2: `7ac453125cd0f7fe51f1260ec80ed1c923d5455a1f16d4e2c8b6e2be9b827c1b`
- Identical: yes. The output hash also matches the repository's
  `entry.png` byte for byte.

The program uses only the standard library (`pathlib`, `sys`,
`hashlib`), makes no network calls, and only copies the shipped
image. After copying it re-reads the output and checks its size and
SHA-256 before reporting success.

Re-test after the 2026-12-04 rewrite of `main.py` (chunked copy plus
hash verification): two runs in sequence, same output both times,
SHA-256 `7ac453125cd0f7fe51f1260ec80ed1c923d5455a1f16d4e2c8b6e2be9b827c1b`,
identical to the repository's `entry.png`.

## Visual check

The rendered image was inspected visually: masthead names the day
("FRIDAY · 4 DECEMBER 2026"), the lead story and six cards are fully
inside their boxes with no clipped text, the "ALSO TODAY" strip and
the footer are clear of each other, and all text is legible at full
size and at 300 px across.

## Facts

Every story in the image was verified against same-day reporting on
2026-12-04; see SOURCES.md for the source of each item. Stories that
were announced on 3 December (EU migration deal, Serbia boycott,
DoorDash breach, Mexico arrests, Nvidia hearing) were excluded.
