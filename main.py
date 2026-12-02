"""Placard from 3026 — a one-line entry for make.fun.

A museum label from the year 3026 explains the remote control: a 2026
ritual wand that humans pointed at a glowing wall and shouted at daily,
firmly believing it obeyed.
"""

import os
from pathlib import Path

LINE = "EXHIBIT 7: \"REMOTE CONTROL\" — a 2026 ritual wand. Humans pointed it at a glowing wall and shouted at it daily, believing it obeyed."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote one line to {target}")


if __name__ == "__main__":
    main()
