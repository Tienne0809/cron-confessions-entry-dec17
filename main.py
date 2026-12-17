"""Cron Job Confessions — one 140-character excuse, written to /output/entry.txt."""

import os

LINE = (
    "Confession: I knew at minute three it was meant to be monthly "
    "— I just wanted to see if you'd stop me before 43,200."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
