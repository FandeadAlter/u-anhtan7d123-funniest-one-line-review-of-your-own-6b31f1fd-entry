#!/usr/bin/env python3
"""Bold Minimalism, Twelve Months - one-line review entry."""
import os
from pathlib import Path

ENTRY = "Critics praised my 2026 for bold minimalism—specifically moving the same laundry pile between bed and chair for twelve unbroken months."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range 1-200"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    out = output_dir / "entry.txt"
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
