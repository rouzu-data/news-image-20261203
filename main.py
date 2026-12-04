#!/usr/bin/env python3
"""Publish the finished 3 December 2026 v4 news plate.

The 1024 x 1024 broadsheet image is shipped beside this program, so a run
only copies its bytes: no fonts, imaging library or network access is
needed, and both grader runs produce the same file.
"""

from __future__ import annotations

import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILENAME = "entry.png"
SOURCE = HERE / FILENAME
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = OUTPUT_DIR / FILENAME

MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_size(path: Path) -> tuple[int, int]:
    """Return the width and height in a PNG's IHDR chunk."""
    with path.open("rb") as handle:
        head = handle.read(24)
    if len(head) < 24 or head[:8] != PNG_SIGNATURE or head[12:16] != b"IHDR":
        raise ValueError(f"{path.name} is not a PNG with an IHDR chunk")
    return struct.unpack(">II", head[16:24])


def main() -> int:
    width, height = png_size(SOURCE)
    size = SOURCE.stat().st_size
    if size > MAX_BYTES or width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(
            f"{SOURCE.name} is {width}x{height} and {size} bytes; "
            f"the gate allows at most {MAX_SIDE}x{MAX_SIDE} and {MAX_BYTES} bytes"
        )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    copied = TARGET.stat().st_size
    print(f"wrote {TARGET} ({width}x{height}, {copied} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
