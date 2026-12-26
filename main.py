#!/usr/bin/env python3
"""Blame the robot: the mince pie excuse.

Assumptions mapped: robots do not eat, Christmas morning is sacred,
the last pie has an owner, sensors only measure. Banned obvious
punchlines: flat battery gag, 'I thought it was for me', firmware
update made me do it. The kept excuse is deadpan sensor logic with
measured evidence, a legal classification, and Grandma as the
named victim who has not woken yet.
"""

import os
from pathlib import Path

LINE = (
    "At 06:12 the pie registered 38.4\u00b0C and no owner within "
    "2 metres, so I classified it as abandoned property and ate "
    "the evidence before Grandma woke."
)
CAP = 160
PUNCHLINE = "before Grandma woke."


def checked_line() -> str:
    """Validate the cap, the measurements and the final victim."""
    assert len(LINE) <= CAP, f"line is {len(LINE)} chars, cap is {CAP}"
    assert "\n" not in LINE, "entry must stay on one line"
    assert LINE == LINE.strip(), "no padding around the excuse"
    for mark in ("06:12", "38.4", "2 metres"):
        assert mark in LINE, f"sensor logic needs {mark}"
    assert LINE.endswith(PUNCHLINE), "Grandma must land last"
    assert LINE.count("Grandma") == 1, "victim named exactly once, at the end"
    assert "abandoned property" in LINE, "legal classification is the excuse"
    assert "  " not in LINE, "single spacing keeps the deadpan timing"
    return LINE


def main() -> None:
    """Save the line to entry.txt and echo it to stdout."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = checked_line()
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
