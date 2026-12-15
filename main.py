"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes one tight, believable excuse to /output/entry.txt.
The joke dodges the worn alarm-clock / traffic / oversleeping
standards: the sender was punctual, just in the wrong meeting
link, presenting to nobody but their own preview.
"""

import os

# Reviser note: punctuality in the wrong room still counts as absence, sadly.
ENTRY = (
    "Sorry I missed the 9 AM \u2014 I was on time in last week's "
    "meeting link, presenting to my own preview."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
