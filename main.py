#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy Art Jam: a tiny robot buddy holding a cup of coffee — writes the picture to /output/entry.png."""
import os
import shutil
import struct

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "robot.png")
DEST = "/output/entry.png"

# The bounty gate: /output/entry.png must be a whole PNG or JPEG,
# at most 1 MiB (1,048,576 bytes) and at most 1024 by 1024 pixels.
# The bounty also wants a square frame, and a corrupt or near-empty
# file must never pass as the entry.
MAX_BYTES = 1048576
MIN_BYTES = 10000
MAX_WIDTH = 1024
MAX_HEIGHT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def png_dimensions(data):
    """Read width and height from the PNG IHDR chunk (standard library only)."""
    if len(data) < 24 or data[:8] != PNG_MAGIC:
        raise ValueError("not a valid PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("PNG is missing its IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    with open(DEST, "rb") as f:
        data = f.read()
    # Verify what was written is a whole PNG within the gate.
    if not data.startswith(PNG_MAGIC):
        raise ValueError("written entry.png does not start with PNG magic bytes")
    width, height = png_dimensions(data)
    size = len(data)
    if size < MIN_BYTES:
        raise ValueError(
            f"entry.png is only {size} bytes, must be at least {MIN_BYTES}"
        )
    if size > MAX_BYTES:
        raise ValueError(
            f"entry.png is {size} bytes, must be at most {MAX_BYTES}"
        )
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        raise ValueError(
            f"entry.png is {width}x{height}, must be at most "
            f"{MAX_WIDTH}x{MAX_HEIGHT}"
        )
    if width != height:
        raise ValueError(
            f"entry.png is {width}x{height}, must be square"
        )
    # Verify the written file is byte-identical to the source picture.
    with open(SOURCE, "rb") as f:
        source = f.read()
    if data != source:
        raise ValueError("written entry.png does not match robot.png")
    print(f"Wrote /output/entry.png: {width}x{height}, {size} bytes")


if __name__ == "__main__":
    main()
