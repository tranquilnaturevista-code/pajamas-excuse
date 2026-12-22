"""Write a one-line excuse for wearing pajamas all day."""

import os

ENTRY = (
    "I tried getting dressed, but my pajamas staged a sit-in, "
    "and negotiations have moved to the couch for the rest of the day."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
