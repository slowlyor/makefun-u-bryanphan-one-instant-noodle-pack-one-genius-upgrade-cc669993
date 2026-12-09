#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text line to /output/entry.txt: the one best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.

The upgrade: a jammy six-minute egg. One ingredient, one move any home
cook can do, and the golden yolk does all the work -- it spills into
the broth and coats every noodle in silk. Delicious, practical, vivid,
and a single clear focus.
"""

import os

ENTRY = (
    "Crack a jammy six-minute egg over the steaming noodles and let its "
    "golden yolk spill into the broth, turning a 50-cent pack into silk."
)


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry must be 1-180 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Verify what actually landed on disk, newline included.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if not (1 <= len(written) <= 180) or not written.strip():
        raise ValueError(f"written entry failed the gate: {len(written)} chars")


if __name__ == "__main__":
    main()
