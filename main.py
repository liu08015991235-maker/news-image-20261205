"""News image entry for Saturday 5 December 2026.

The repository ships the finished front-page image as entry.png.
This program (Python 3.13, standard library only, no network)
copies that image to the output location, byte for byte, so two
runs always produce identical bytes.

Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    size = target.stat().st_size
    if size > 1048576:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB cap")
    # The gate also caps the picture at 1024 x 1024: read the PNG
    # header (bytes 16-24 hold width and height) and refuse larger.
    head = target.read_bytes()[:24]
    if head[:8] == b"\x89PNG\r\n\x1a\n":
        width = int.from_bytes(head[16:20], "big")
        height = int.from_bytes(head[20:24], "big")
        if width > 1024 or height > 1024:
            raise SystemExit(f"entry.png is {width}x{height}, over 1024x1024")


if __name__ == "__main__":
    main()
