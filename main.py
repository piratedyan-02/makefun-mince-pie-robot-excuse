#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Blame the Robot: The Mince Pie Excuse-Off"
($2 pot, 8 paid, free entry,
https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf),
by @piratedyan-02.
Gate: at most 160 characters.
Fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = (
    "You left it for Santa, Santa never filed a claim, and my "
    "unattended-food protocol is ruthless. I regret it, but the pie "
    "has been safely archived."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry outside gate"
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
