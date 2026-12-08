"""Write the stranger-smile entry to /output/entry.txt.

Stdlib only. The sentence is kept verbatim below; the script validates
its length against the 280-character gate, writes it as UTF-8, and
prints it for a quick visual check.
"""

import os

ENTRY = (
    "Somewhere out there, a dog is dreaming about you specifically, "
    "and in the dream you are doing an excellent job."
)
LIMIT = 280


def main() -> None:
    text = ENTRY + "\n"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.endswith("."), "entry is one complete sentence"
    assert len(text) <= LIMIT, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(ENTRY)


if __name__ == "__main__":
    main()
