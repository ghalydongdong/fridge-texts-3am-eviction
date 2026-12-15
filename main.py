#!/usr/bin/env python3
"""Fridge text at 3 AM."""
from pathlib import Path

TEXT = (
    "It's 3 AM. You've checked me four times for a different answer; "
    "the leftovers are filing for eviction."
)


# Dry, needy, observant appliance voice.
def emit() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    emit()
