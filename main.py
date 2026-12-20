#!/usr/bin/env python3
"""Write one funny out-of-office auto-reply line to /output/entry.txt."""

import os

ENTRY = (
    "Out of office until Monday: Grandpa demanded a 5 a.m. fishing "
    "rematch, loser washes dishes all month, and I will not be humbled "
    "by an 84-year-old in Crocs again."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = os.path.join(os.getcwd(), "out")
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
