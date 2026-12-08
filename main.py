#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes a single line, spoken in the CAPTCHA challenge's own voice, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set for local
testing). Standard library only.
"""

import os
import stat

LINE = (
    "Prove you're human. I failed this same test this morning, so take "
    "your time -- I'll just sit here, quietly judging your bicycles."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
