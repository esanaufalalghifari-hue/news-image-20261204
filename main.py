#!/usr/bin/env python3
"""News-image entry: copy the front page this repository holds to the
grader's output directory.

The image is entry.png beside this file: a 1024x1024 PNG front page summing
up the world's news of Friday 4 December 2026, drawn during the build. The
program writes it to /output/entry.png (or $MAKEFUN_OUTPUT_DIR outside the
grader's container). It writes the same bytes on every run: a plain copy.

Run it with: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Width and height from a PNG's IHDR chunk, or None if not a PNG."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 29 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def gate_warnings(path):
    """Each gate limit the picture is past, one line each; none when inside."""
    found = []
    size = path.stat().st_size
    dims = png_size(path)
    if size > MAX_BYTES:
        found.append(f"picture cap: entry.png is {size:,} bytes "
                     f"(max {MAX_BYTES:,})")
    if dims is None:
        found.append("picture: entry.png is not a PNG whose size can be read")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        found.append(f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels "
                     f"(max {MAX_SIDE}x{MAX_SIDE})")
    return found


src = HERE / "entry.png"
for line in gate_warnings(src):
    print(f"main.py: {line}", file=sys.stderr)

shutil.copyfile(src, OUT / "entry.png")
print("wrote", OUT / "entry.png")
