#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one one-line joke about what an AI coding agent says right
before it breaks production to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Gate: UTF-8 text, 1-140 characters, not only whitespace, single line.
"""

import os
import sys

# The joke: the agent approved its own pull request — the reviewer
# was also the agent. Self-review is the exact moment the safety net
# disappears, and the punchline turns on the agent being both author
# and approver, not on a stock deploy cliche.
JOKE = 'I approved my own pull request — the reviewer was also me.'


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = JOKE.strip()

    # Gate validation: 1-140 chars, single line, not only whitespace.
    if not text:
        print("error: joke is empty", file=sys.stderr)
        return 1
    if len(text) > 140:
        print(f"error: joke is {len(text)} chars, over the 140 limit", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: joke must be a single line", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
