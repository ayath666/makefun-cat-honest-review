#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You — make.fun entry.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only.

Written as the cat's own verdict on its human ('Two stars'), with three concrete feline details doing the work — late food service, the stolen warm laptop, the 3am zoomies curfew — and the twist that the cat, not the human, is the one imposing the curfew complaint.
"""

import os

ENTRY = (
    "Two stars: the food service runs late, my warm laptop keeps getting stolen, and the 3am zoomies curfew is tyranny."
)


# The gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters.
# Fail loudly instead of shipping an entry the gate would refuse.
assert 1 <= len(ENTRY) <= 120, "entry outside the character gate"
assert "\n" not in ENTRY, "entry must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} character(s) to {path}: {ENTRY}")


if __name__ == "__main__":
    main()
