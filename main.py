#!/usr/bin/env python3
"""Deliver the 4 December 2026 front page to the grader.

This program is the entry point for the make.fun bounty "Sum up
4 December's world news in one image". The newspaper page was drawn
in advance and is stored in this repository as ``entry.png``. The
bounty rules state that the simplest valid program is one that copies
an image the repository already holds, and this program does exactly
that: it places the stored page at ``/output/entry.png``.

It relies only on the Python 3.13 standard library, contacts no
network, and writes identical bytes on every run, because the output
is a verbatim copy of a file that does not change.
"""

import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
DESTINATION = Path("/output/entry.png")
CHUNK = 64 * 1024


def publish() -> int:
    """Copy the stored front page to the output location."""
    if not SOURCE.is_file():
        print(f"cannot find {SOURCE}", file=sys.stderr)
        return 1
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    moved = 0
    with SOURCE.open("rb") as reader, DESTINATION.open("wb") as writer:
        while True:
            block = reader.read(CHUNK)
            if not block:
                break
            writer.write(block)
            moved += len(block)
    print(f"wrote {DESTINATION} ({moved} bytes)")
    return 0 if _matches(moved) else 1


def _matches(moved: int) -> bool:
    """Check the copy landed intact by comparing size and hash."""
    if DESTINATION.stat().st_size != moved:
        print("output size mismatch", file=sys.stderr)
        return False
    if _digest(SOURCE) != _digest(DESTINATION):
        print("output hash mismatch", file=sys.stderr)
        return False
    return True


def _digest(path: Path) -> str:
    """Return the SHA-256 hex digest of a file, read in chunks."""
    import hashlib

    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while True:
            block = handle.read(CHUNK)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    return publish()


if __name__ == "__main__":
    sys.exit(main())
