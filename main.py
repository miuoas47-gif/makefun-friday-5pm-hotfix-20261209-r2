#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix commit line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic: no arguments, no randomness, no clock, no network.
"""

import os
import stat

LINE = "hotfix: Friday deploy broke login; fixed"


def main():
    # Gate: the competition requires a single line of 1-100 chars with no
    # leading/trailing whitespace; fail loudly instead of writing bad output.
    if not (1 <= len(LINE) <= 100) or LINE.strip() != LINE:
        raise SystemExit(f"invalid commit line: {LINE!r} (must be 1-100 chars, no surrounding whitespace)")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
