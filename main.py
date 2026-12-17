#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

Writes the entry picture to /output/entry.png. The artwork is an
original Pixar-style scene made for this bounty: a tiny, earnest
kitchen robot dusted in flour, chef hat squashed sideways, both arms
raised in oversized red oven mitts, proudly holding up a hilariously
lopsided sourdough loaf almost as big as itself -- one half a tall
golden dome, the other sagging down like a melting landslide. The
robot beams with pride and clearly has not noticed the loaf is
crooked. That single comic idea reads at thumbnail size.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ARTWORK = os.path.join(HERE, "artwork.png")
OUTPUT = "/output/entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1_048_576  # bounty gate: at most 1 MiB


def png_dimensions(data):
    """Read (width, height) from the PNG IHDR chunk, rejecting non-PNGs."""
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("artwork is not a PNG file")
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("artwork PNG has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def validate_gate(data):
    """Enforce the bounty gate before anything is written to /output."""
    if not data:
        raise ValueError("artwork is empty")
    if len(data) > MAX_BYTES:
        raise ValueError(f"artwork is {len(data)} bytes, over the 1 MiB gate")
    if png_dimensions(data) != EXPECTED_SIZE:
        raise ValueError(
            f"artwork must be exactly {EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}"
        )
    if b"IEND" not in data[-16:]:
        raise ValueError("artwork PNG is truncated: no IEND chunk at the end")


def main():
    with open(ARTWORK, "rb") as handle:
        data = handle.read()
    validate_gate(data)
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(ARTWORK, OUTPUT)
    # Byte-identical output on every run: verify what landed on disk.
    with open(OUTPUT, "rb") as handle:
        written = handle.read()
    if written != data:
        raise ValueError("written entry.png differs from artwork.png")
    print(f"wrote {OUTPUT}: {len(data)} bytes, 1024x1024 PNG")
    return 0


if __name__ == "__main__":
    sys.exit(main())
