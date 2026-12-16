#!/usr/bin/env python3
"""Office One-Liner: one funny line about office life."""

import os
from pathlib import Path

ENTRY = (
    "Our office printer has witnessed every deadline panic "
    "and still acts like it is the one under pressure."
)


def main() -> None:
    """Print the one-liner and save it for the grader."""
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
