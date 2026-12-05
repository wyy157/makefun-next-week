"""One Line on Next Week: Bitcoin and AI Agents.

Writes the entry line to /output/entry.txt.
"""

import os

LINE = (
    "Next week Bitcoin closes at $51,000 after every AI agent on the market "
    "independently reaches the same conclusion: buy the dip, hold it, and "
    "let the humans spend the week arguing about why."
)


def main():
    # Gate: the entry must be a single sentence of 1-280 characters.
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 chars"
    assert LINE.count(".") == 1, "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
