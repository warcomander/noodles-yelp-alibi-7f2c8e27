"""One-line Yelp review, spoken by the packet itself."""

import os

ENTRY = (
    "★★☆☆☆ At 2:09 a.m. Priya logged my 1,820mg of sodium as "
    "'1 cup broth, homemade,' ate all 510 calories in the fridge "
    "light, and closed the app — I'm not dinner, I'm her alibi."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
