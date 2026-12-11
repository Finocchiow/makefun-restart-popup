#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup (make.fun).

Writes one plain-text line (126 of 199 characters) to entry.txt in the
output directory. The popup is honest about both buttons: restarting
costs the unsaved form and one of the 40 tabs, and "remind me later"
is a lie the user has already told 14 times.
"""

import os
from pathlib import Path

LINE = (
    "Restart required. [Restart now: lose the unsaved form, reopen "
    "39 of 40 tabs] [Remind me in 10 minutes, like the last 14 times]"
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
