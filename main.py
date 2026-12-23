"""Funniest one-line excuse your elevator gave for stopping between floors.

Exactly one line, first-person elevator voice, 160 characters or fewer.
The joke needs one concrete petty detail, so the grudge is specific:
a particular passenger, a particular habit, and a machine keeping score.
"""

import os
from pathlib import Path

LINE = (
    "I stopped between 4 and 5 because the man from 6 presses every "
    "button, then sighs at me like I'm the one wasting his life. "
    "Consider this my sigh back."
)


def main() -> None:
    assert len(LINE) <= 160, len(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
