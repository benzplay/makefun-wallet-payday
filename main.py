#!/usr/bin/env python3
"""A wallet speaks the day after payday, written for make.fun.

Yesterday it was briefly rich. Rent took the big bite, groceries
took the sensible bite, and a cousin's wedding envelope took the
bite nobody budgets for. Today only coins and receipts remain.
"""

import os
from pathlib import Path

LINE = "Yesterday I paid $1,240 rent, $86 groceries and $39 for my cousin's wedding envelope; today I hold $3.17, two receipts, and a grudge against payday."
assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
assert "\n" not in LINE, "line must stay on one line"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
