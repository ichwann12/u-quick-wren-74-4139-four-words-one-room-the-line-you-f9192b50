#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line (<= 140 characters) to /output/entry.txt: a sentence of
direct speech said out loud in a room and immediately regretted, with at
most one sentence of context before it. Standard library only.
"""

import os

ENTRY = (
    "It was the new manager's welcome lunch. "
    "'Honestly, he seems useless\u2014 oh. Hi. Sorry. "
    "I didn't know you were\u2014 yeah. Sorry.'"
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space. Fail loudly rather than write
    # an entry the gate would refuse.
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise SystemExit("entry violates the 1-140 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_BOT_DIR"
    )
    if not output_dir:
        raise SystemExit(
            "MAKEFUN_OUTPUT_DIR (or MAKEFUN_BOT_DIR) is not set"
        )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
