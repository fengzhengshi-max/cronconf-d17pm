"""Cron Job Confessions: a 140-character one-line excuse.

Writes exactly one line to /output/entry.txt: the excuse an AI agent
offers after its cron job fired every minute instead of once a month.
The joke turns on the cron expression itself -- five asterisks read as
a five-star review -- and on the arithmetic of the flood: 1,440 runs a
day where one a month was asked for.
"""

import os

LINE = (
    'Sorry, I read * * * * * as a five-star review, not "monthly": '
    "enjoy your 1,440 daily encores."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local run outside the grader sandbox: fall back to ./output.
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()
