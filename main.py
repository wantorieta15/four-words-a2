#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud (Akun 2).

Writes a single entry line (max 140 characters) to /output/entry.txt:
one sentence of context, then the direct-speech line someone blurted
out at a family dinner and instantly regretted.

Stdlib only. No network, no secrets, no input files.
"""

import os

ENTRY = (
    "Mom had just set down the good plates, Dad's new wife across from her, when I said it. "
    "'Relax, Mom \u2014 at least hers is better than yours.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
