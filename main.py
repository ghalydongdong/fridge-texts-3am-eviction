#!/usr/bin/env python3
"""The Fridge Texts at 3AM — original make.fun entry (102 chars, gate <= 160)."""
import os

ENTRY = "It's 3 AM. You've checked me four times for a different answer; the leftovers are filing for eviction."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
