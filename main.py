"""Write one sentence that makes a stranger smile to /output/entry.txt.

Stdlib only. The entry is kept verbatim below, validated against the
280-character limit (including the trailing newline), written as UTF-8,
and printed for a quick visual check.
"""

import os

ENTRY = "Somewhere out there, a dog is dreaming about you specifically, and in the dream you are doing an excellent job."
LIMIT = 280


def main() -> None:
    text = ENTRY + "\n"
    assert len(text) <= LIMIT, len(text)
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} characters, limit is {LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(ENTRY)


if __name__ == "__main__":
    main()
