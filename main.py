"""The One Reply That Ends Any Group-Chat Argument.

Writes a single deadpan ruling, twenty words long, to
/output/entry.txt. The ruling makes evidence-gathering the losing
move, adjourns the thread, and forces the next message to be a
snack order instead of another argument.
"""

import os

LINE = (
    "Ruling: first person to screenshot this argument as evidence "
    "loses. Court adjourned. Next message is a snack order, "
    "no appeals."
)


MAX_CHARS = 280
MAX_WORDS = 25


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert len(line.split()) <= MAX_WORDS, len(line.split())
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
