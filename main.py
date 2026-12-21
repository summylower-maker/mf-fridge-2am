#!/usr/bin/env python3
"""Write this entry's one line to the output directory.

The entry line lives in entry.txt next to this file. This program reads
it and writes it, unchanged, to entry.txt inside the directory named by
the MAKEFUN_OUTPUT_DIR environment variable.
"""

import os
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8")
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
