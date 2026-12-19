#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — entry program.

Writes a single sentence to entry.txt in the output directory.
Stdlib only; deterministic; never deletes the output directory.
"""

import os
from pathlib import Path

LINE = (
    "At 12:09 a.m. I opened the fridge, stared at cold pasta, "
    "and got beeped at — an appliance staging an intervention."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    # Input is accepted for harness compatibility; the line is fixed.
    _input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    if not 1 <= len(LINE) <= 280 or LINE != LINE.strip():
        raise ValueError("entry line must be 1-280 characters, unpadded")
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
