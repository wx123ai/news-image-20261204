#!/usr/bin/env python3
"""make.fun bounty: Sum up 4 December's world news in one image.

The front-page image is pre-rendered and shipped in this repository as
entry.png (the brief explicitly allows this: "the simplest program copies
an image the repository holds"). This entrypoint only copies that file to
/output/entry.png, using the Python standard library and no network, so
two runs always produce identical bytes.

Run: python3 main.py
"""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
IMAGE = os.path.join(ROOT, "entry.png")
TARGET = "/output/entry.png"


def run() -> int:
    if not os.path.isfile(IMAGE):
        print("entry.png missing from repository root", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(IMAGE, TARGET)
    print("wrote", TARGET)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
