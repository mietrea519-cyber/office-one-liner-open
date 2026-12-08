#!/usr/bin/env python3
"""The Office One-Liner Open — one sharp joke about office life.

Writes a single office joke to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The output directory itself is never deleted: on the grader it is a mount
point, so only the file inside it is written.
"""

import os

JOKE = (
    "I told my manager I'm blocked, so he scheduled a meeting to unblock me "
    "\u2014 now I'm blocked by the meeting about being blocked."
)


def main() -> None:
    if not 1 <= len(JOKE) <= 280 or not JOKE.strip():
        raise SystemExit("joke fails the gate: must be 1-280 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"wrote {len(JOKE)} characters to {path}")


if __name__ == "__main__":
    main()
