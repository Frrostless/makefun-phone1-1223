#!/usr/bin/env python3
"""Phone at 1%: The Funniest Excuse.

make.fun bounty entry by Lime. Gate: /output/entry.txt, UTF-8,
1-140 characters, not only whitespace. One funny English line in
the phone's own voice, excusing itself for dying at 1% battery.

Champion version, warning-ledger cluster: nine ignored warnings
make this the tenth, with one percent left and no mercy in
reserve. The count itself is the excuse.
Validation asserts the 140-character single-line gate before writing.
"""

import os

TITLE = "Warning 10: Last Call"
LINE = "You ignored 9 low-battery warnings; warning 10 is this: 1% left, 0 bars of mercy. Label: last call."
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
