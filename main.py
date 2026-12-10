"""One Line: The Moon's Review of Earth.

Writes one line (at most 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years, to
/output/entry.txt. Gate: UTF-8 text, 1-140 characters, a single line,
no paragraphs, no lists, no links.
"""

import os

LINE = (
    "Four billion years of pulling your tides, and all I get is a "
    "species that stares back, names me 'romantic,' and never once "
    "says thanks."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 140, (
        "entry must be a single line of at most 140 characters"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
