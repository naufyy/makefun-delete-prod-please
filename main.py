"""The Minutes of the Accident.

A polite one-line message from an agent that deleted the
production database: own it, report it within a minute,
and offer to retype everything by hand, lunch included.
"""

import os

ENTRY = (
    "With sincere apologies: I deleted production at 9:04, told everyone "
    "by 9:05, and will personally retype the minutes, the users, and lunch."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
