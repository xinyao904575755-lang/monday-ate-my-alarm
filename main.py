#!/usr/bin/env python3
"""Monday Ate My Alarm: one funny excuse line, 160 characters or fewer.

Writes exactly one line to /output/entry.txt and sets mode 0644 so the
scorer can read it.
"""

import os

EXCUSE = (
    "I set three alarms. All three looked at Monday, unionized, and went "
    "back to sleep. I'm the only one who showed up."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
    assert 1 <= len(EXCUSE) <= 160, f"excuse is {len(EXCUSE)} chars"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
