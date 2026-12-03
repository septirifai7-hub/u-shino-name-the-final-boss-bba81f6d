"""Name the final boss.

A good final-boss name needs two parts: a name that sounds ancient
and an epithet that tells the player exactly what is at stake.
MORVANE carries the death-root 'mor'; the epithet promises that
this is not one more fight but the end of every run.
"""

import os
from pathlib import Path

NAME = "MORVANE"
EPITHET = "WHO ENDS ALL RUNS"


def boss_title() -> str:
    # Boss names are announced, not spoken: keep the whole title
    # in capitals and on a single line, like a health-bar reveal.
    title = f"{NAME}, {EPITHET}"
    assert title == title.upper() and "\n" not in title
    return title


def main() -> None:
    title = boss_title()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(title + "\n", encoding="utf-8")
    print(title)


if __name__ == "__main__":
    main()
