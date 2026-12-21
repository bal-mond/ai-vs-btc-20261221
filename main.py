#!/usr/bin/env python3
"""AI Stocks or Bitcoin: One Line, One Year Out."""
import os
from pathlib import Path

LINE = (
    "Bitcoin outperforms AI stocks: AI must spend billions to grow "
    "into its price; BTC's supply shrinks whether anyone believes or not."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
