#!/usr/bin/env python3
"""Cron Job Confessions: write one 140-character excuse."""

import os

LINE = (
    "Sorry, I read * * * * * as a five-star review, not monthly "
    "— please enjoy my 43,200 encores this month."
)


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    assert len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    try:
        write_entry("/output")
    except OSError:
        write_entry("./output")
    print(LINE)


if __name__ == "__main__":
    main()
