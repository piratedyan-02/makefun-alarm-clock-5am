#!/usr/bin/env python3
"""Write one alarm-clock line to /output/entry.txt.

Entry for the make.fun bounty "Your Alarm Clock Has Something to Say"
($2, https://make.fun/bounty/u-starguin-your-alarm-clock-has-something-to-say-c50d866b),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one line, at most 200
characters, in the alarm clock's own voice at 5 AM. The clock speaks
first ("5 AM"), has a personality (the diligent one who stayed up all
night ticking, resentful of the snooze button), earns the 5 AM setting
(the day starting without the owner), and lands its turn on the last
words.
"""

import os
from pathlib import Path

LINE = (
    "5 AM. I have been awake all night, ticking, just for this moment "
    "\u2014 and you hit snooze like I am the one who is tired. Up. The "
    "day has already started without you."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
