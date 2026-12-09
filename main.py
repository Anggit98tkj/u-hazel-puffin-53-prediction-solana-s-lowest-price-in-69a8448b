"""Write the SOL lowest price prediction entry to /output/entry.txt.

Stdlib only. The entry is one exact price plus a concrete reason.
"""

import os

ENTRY = (
    "Lowest SOL $57.42 in the next 24 hours: $58 support breaks on its "
    "fourth test and the 15 percent weekly slide drives price toward "
    "the Dec 6 low of $56.49."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
