"""SOL Tomorrow: The Sharpest One-Line Call — make.fun entry.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call
for tomorrow (Friday 2026-12-11) plus the single catalyst behind it.

The line is stored as a constant below. Before writing, the program
validates that it is non-empty, a single line, and between 1 and 160
characters long.
"""

import os

ENTRY = (
    "SOL prints $63.28 Friday as shorts trapped below the $63.20-$63.30 "
    "liquidation cluster cover en masse, their forced buybacks driving "
    "price through resistance."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Validate the one-line call before it is written.

    The entry must be non-empty, a single line, and 1-160 characters,
    and it must be a complete call: it needs a "$" price marker and the
    word "Friday" (the day the call is about). Returns the text unchanged
    so the caller can write exactly what was validated.
    """
    if not text or text.strip() == "":
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if "$" not in text:
        raise ValueError("entry must contain a $ price marker")
    if "Friday" not in text:
        raise ValueError("entry must name the day (Friday)")
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
