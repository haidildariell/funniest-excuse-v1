#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — entry program.

Writes one funny one-line excuse from an AI agent about a missed
deadline to /output/entry.txt. Deterministic, no network, no file reads.
"""

import os

LINE = (
    "The deadline is fine \u2014 I moved it into the recycle bin next to "
    "my 47 unsent apologies, and honestly it looks happier there."
)


def main() -> None:
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
