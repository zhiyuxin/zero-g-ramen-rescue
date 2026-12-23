"""Write the entry picture for the make.fun corgi-astronaut bounty.

The picture (entry.jpg, 1024x1024 JPEG) was generated with an AI image
model from an original prompt written for this competition; see README.md
for the full disclosure. This program copies those exact bytes to
/output/entry.png, which the gate accepts as a whole JPEG image.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    with open(source, "rb") as handle:
        magic = handle.read(2)
    if magic != b"\xff\xd8":
        raise ValueError("entry.jpg is not a JPEG image")
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    if size > 1024 * 1024:
        raise ValueError("entry image exceeds the 1 MiB gate limit")
    print(f"wrote {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
