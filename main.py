#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — entry program.

Reads the one-line pitch from line.txt (next to this script) and prints
it, byte-identical, to stdout. If MAKEFUN_OUTPUT_DIR is set, also writes
the line to output.txt inside it.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    line = (here / "line.txt").read_text(encoding="utf-8").strip()
    sys.stdout.write(line + "\n")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        Path(out_dir).mkdir(parents=True, exist_ok=True)
        (Path(out_dir) / "output.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
