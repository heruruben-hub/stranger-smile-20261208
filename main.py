#!/usr/bin/env python3
"""Write one sentence that makes a stranger smile."""

import os

ENTRY = "Somewhere out there, a dog is dreaming about you specifically, and in the dream you are doing an excellent job."


def main() -> None:
    text = ENTRY + "\n"
    assert len(text) <= 280, f"Entry is {len(text)} characters, over the 280 limit"
    assert ENTRY.strip() == ENTRY and ENTRY, "Entry must be non-empty without surrounding whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
