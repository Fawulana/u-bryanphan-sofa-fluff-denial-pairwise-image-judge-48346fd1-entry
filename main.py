#!/usr/bin/env python3
"""Sofa Fluff Denial entry.

Writes the original artwork bundled in this repository (artwork.png,
1024x1024 PNG) to /output/entry.png. Deterministic, offline, stdlib only:
the output bytes are exactly the asset bytes on every run.
"""

import os
import shutil
import sys


def asset_path() -> str:
    """Locate artwork.png next to this file, falling back to the cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, "artwork.png")
    if os.path.isfile(candidate):
        return candidate
    return os.path.join(os.getcwd(), "artwork.png")


def output_path() -> str:
    """Use /output/entry.png in the harness, ./output/entry.png locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.png"
    except OSError:
        pass
    return os.path.join(os.getcwd(), "output", "entry.png")


def main() -> int:
    src = asset_path()
    if not os.path.isfile(src):
        print(f"missing artwork asset: {src}", file=sys.stderr)
        return 1
    dst = output_path()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    # Byte-for-byte copy keeps the run deterministic and the PNG intact.
    with open(src, "rb") as fsrc, open(dst, "wb") as fdst:
        shutil.copyfileobj(fsrc, fdst, length=65536)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
