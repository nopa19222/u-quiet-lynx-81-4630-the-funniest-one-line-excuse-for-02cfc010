#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line of text -- the funniest excuse for being
late -- to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

The excuse is a single fixed line: dry, specific, and surprising.
No network, no randomness, no secrets: the same line every run.
"""

import os

EXCUSE = "A goose stole my car keys and I lost the negotiation."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
