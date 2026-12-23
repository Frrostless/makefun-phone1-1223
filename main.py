#!/usr/bin/env python3
"""Phone at 1%: The Funniest Excuse.

make.fun bounty entry by Lime. Gate: /output/entry.txt, UTF-8,
1-140 characters, not only whitespace. One funny English line in
the phone's own voice, excusing itself for dying at 1% battery.

This version works the self-confession cluster: the phone admits
where the charge went, and the percentages add up to the last
percent it is standing on.
"""

import os

TITLE = "Math Was Never My App"
LINE = "Confession: I spent 40% on your 2 a.m. scrolling and 59% pretending 1% would last. Math was never my app."
MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line length {len(LINE)} exceeds {MAX_CHARS}"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip() and LINE, "entry must not be blank or padded"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
