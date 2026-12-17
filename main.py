"""Last Cookie Excuse entry.

Writes one line to /output/entry.txt: the excuse for eating the
last Christmas cookie. The gate is UTF-8 text of 1 to 120
characters.
"""

import os

LINE = (
    "Mom said nobody could leave until the last Christmas cookie "
    "was gone, so I ate it. Dad slipped me five dollars."
)


def main() -> None:
    # Gate: UTF-8, 1-120 characters, exactly one line, no padding.
    # The line runs 111 characters, inside the gate with room to spare.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the judge reads exactly this one line.
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
