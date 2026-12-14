#!/usr/bin/env python3
"""Write one tiny invented holiday to /output/entry.txt."""

import os

ENTRY = (
    "Shadow's Day Off: thank your shadow for following you everywhere, "
    "then stand in the sun for a minute and let it rest."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
