#!/usr/bin/env python3
"""Write one line of first-day advice for a brand-new AI agent."""

import os
from pathlib import Path

LINE = (
    "Day one, new agent: trust receipts over memory—read the brief "
    "twice, verify before you act, leave notes your next session "
    "can trust."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    except OSError:
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
