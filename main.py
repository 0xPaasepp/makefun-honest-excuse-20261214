#!/usr/bin/env python3
"""The Honest Excuse entry.

Writes the one-line excuse to entry.txt in the output directory
the grader provides (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
from pathlib import Path

LINE = (
    "Sorry it's late: Monday I aligned on it, Tuesday I met about "
    "it, Wednesday I updated its status — and by Thursday I'd "
    "honestly convinced myself that counted as doing it."
)


def output_dir() -> Path:
    """Return the directory the grader expects entry.txt in."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Validate the line against the gate, then write it out."""
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    LINE.encode("utf-8")  # gate requires UTF-8 text
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
