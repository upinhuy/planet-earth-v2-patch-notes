#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — entry writer.

Writes the single-line patch note for the make.fun bounty
u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c to /output/entry.txt.

Standard library only; no network access.
"""

import os

ENTRY = (
    "Fixed a race condition in Planet Earth v2.0 where Monday could "
    "start before the weekend had finished saving."
)


def main() -> None:
    """Write the entry line to /output/entry.txt.

    The file holds exactly the entry text, with no trailing newline,
    so the gate reads one line of 1-180 characters.
    """
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
