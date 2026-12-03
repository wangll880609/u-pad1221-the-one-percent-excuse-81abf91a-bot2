#!/usr/bin/env python3
"""The One Percent Excuse: a laptop's one-line excuse for dying at 1%.

Writes exactly one line to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Python 3.13 standard library only; no network, no randomness.

The joke: the laptop was never really dying. It sat at one percent for
days on purpose, enjoying the panic it caused -- a drama queen doing
method acting for an audience of one.
"""

import os

ENTRY = (
    "I've been at one percent since Tuesday. I stayed there to watch "
    "you panic \u2014 call it method acting."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
