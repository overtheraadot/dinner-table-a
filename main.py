#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry (account A / overtheraa).

Writes one plain-text sentence stating an unpopular food opinion to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
Deterministic: the same line every run.
"""

import os

ENTRY = (
    "A well-done steak drowned in ketchup is the only honest meal here, "
    "and the chef should thank me for putting it out of its misery."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
