#!/usr/bin/env python3
"""Write the one-line entry for make.fun's Moon-review bounty."""

import os
import sys

ENTRY = (
    "★★★☆☆ Four billion years pulling your tides twice a day; "
    "you left six flags in my Sea of Tranquility and still leave every light on."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 140:
        print(f"entry length {len(ENTRY)} is outside 1-140 characters", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    with open(output_path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY + "\n" or not 1 <= len(written.rstrip("\n")) <= 140:
        print("read-back verification failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
