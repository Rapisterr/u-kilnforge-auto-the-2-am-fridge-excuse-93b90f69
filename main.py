"""The 2 AM Fridge Excuse: write the fridge's one-line excuse to /output/entry.txt."""

import os

LINE = "Sorry, I traded the leftovers for a compliment from the microwave."


def main() -> None:
    # Gate: UTF-8, 1-100 characters, under 15 words, one line.
    assert 1 <= len(LINE) <= 100
    assert len(LINE.split()) < 15
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
