"""One-line restaurant review written by the kitchen smoke detector.

Revised after a local run: the star rating up front reads instantly as a
review, and the toast-to-salmon escalation lands the scream last.
Verified locally: 104 characters, one line.
"""

import os

LINE = "★☆☆☆☆ — the toast was cremated, the salmon was charcoal, and I was the only one honest enough to scream."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
