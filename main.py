"""One line from a suitcase after the trip.

Writes the entry line to /output/entry.txt and self-checks the gate:
UTF-8 text, one line, 1-160 characters, not only white space.
"""

import os

LINE = (
    "You put your knee on my lid to zip me shut, and six days later "
    "I'm still by the door holding your wet swimsuit."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"gate: {len(LINE)} characters, need 1-160"
    assert "\n" not in LINE and "\r" not in LINE, "gate: must be one line"
    assert LINE.strip(), "gate: must not be only white space"
    LINE.encode("utf-8")  # gate: must be UTF-8 encodable
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
