#!/usr/bin/env python3
"""Tucking in the boats.

A lone penguin on the night shift keeps a tiny lighthouse lit, and
its beam flows out like a golden blanket over three sleepy sailboats.
The picture was made with an image model and ships beside this file
as entry.jpg (1024 by 1024); this program validates it and copies it
to the output path the gate reads.
"""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.jpg"
MAX_BYTES = 1_048_576  # gate: at most 1 MiB, 1024 by 1024


def check_picture(data: bytes) -> None:
    if not data:
        raise SystemExit("entry.jpg is empty")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.jpg is {len(data)} bytes, over 1 MiB")
    if data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise SystemExit("entry.jpg is not a whole JPEG")


def main() -> int:
    check_picture(PICTURE.read_bytes())
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PICTURE, out_dir / "entry.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
