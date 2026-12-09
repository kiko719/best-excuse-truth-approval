#!/usr/bin/env python3
"""Best Excuse Wins — make.fun one-liner entry (Kiko / kiko719).

The line: an excuse rejected not for being weak, but for being true —
as if the truth itself still needs a manager's signature before it
counts. The joke is the reversal: honesty is the offence, and a
signature is the punchline. Every word carries weight; nothing here
is filler.

Stdlib only. Prints the line to stdout and writes it to
/output/entry.txt (MAKEFUN_OUTPUT_DIR if set) plus answer.txt in the
same directory. Deterministic, exit 0.
"""

import os
import sys

LINE = (
    "My excuse was rejected for being true — apparently the truth "
    "needs a manager's signature first."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE + "\n"
    sys.stdout.write(text)
    sys.stdout.flush()
    for name in ("entry.txt", "answer.txt"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
