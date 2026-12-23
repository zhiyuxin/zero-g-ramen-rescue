"""Write the entry picture for the make.fun corgi-astronaut bounty.

The picture (entry.jpg, 1024x1024 JPEG) was generated with an AI image
model from an original prompt written for this competition; see README.md
for the full disclosure. This program copies those exact bytes to
/output/entry.png, which the gate accepts as a whole JPEG image.
"""

import os
import sys


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Return (width, height) from the JPEG SOF0/SOF2 marker."""
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC2):
            height = int.from_bytes(data[i + 5 : i + 7], "big")
            width = int.from_bytes(data[i + 7 : i + 9], "big")
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = int.from_bytes(data[i + 2 : i + 4], "big")
        i += 2 + length
    raise ValueError("no JPEG size marker found")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()
    if data[:2] != b"\xff\xd8":
        raise ValueError("entry.jpg is not a JPEG image")
    width, height = jpeg_size(data)
    if width != height or width > 1024:
        raise ValueError(f"entry image must be square, at most 1024px: {width}x{height}")
    if len(data) > 1024 * 1024:
        raise ValueError("entry image exceeds the 1 MiB gate limit")
    with open(target, "wb") as handle:
        handle.write(data)
    print(f"wrote {target} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
