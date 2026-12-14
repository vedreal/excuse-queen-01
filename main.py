"""Write the one-line excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late, my toddler hid my keys in her toy oven "
    "and charged me a biscuit for the location. On my way now."
)


def main() -> None:
    # Gate self-check: UTF-8, 1-140 characters, exactly one line.
    if not 1 <= len(LINE) <= 140 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line of at most 140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
