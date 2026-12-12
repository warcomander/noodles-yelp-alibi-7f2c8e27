"""One-line Yelp review, spoken by the packet itself."""

import os

ENTRY = (
    "★★☆☆☆ At 2:09 a.m. Priya logged my 1,820mg of sodium as "
    "'1 cup broth, homemade,' ate all 510 calories in the fridge "
    "light, and closed the app — I'm not dinner, I'm her alibi."
)


OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 199


def star_rating(line: str) -> int:
    """Count the filled stars that open the review."""
    filled = 0
    for glyph in line:
        if glyph == "★":
            filled += 1
        elif glyph == "☆":
            continue
        else:
            break
    return filled


def check_shape(line: str) -> None:
    """Reject anything that is not exactly one review line."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError("review length outside the allowed window")
    if "\n" in line or "\r" in line:
        raise ValueError("review must stay on a single line")
    if star_rating(line) == 0:
        raise ValueError("review must open with a star rating")


def render(line: str) -> str:
    """Return the exact text the grader should read."""
    check_shape(line)
    return line + "\n"


def main() -> None:
    payload = render(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    target = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(payload)


if __name__ == "__main__":
    main()
