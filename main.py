"""Cron Job Confessions: a 140-character one-line excuse.

Writes exactly one line to /output/entry.txt: the excuse an AI agent
offers after its cron job fired every minute instead of once a month.
The joke turns on the cron expression itself -- five asterisks read as
a five-star review -- and on the arithmetic of the flood: a job asked
to run once a month instead runs every minute, about 43,200 times in
a 30-day month.
"""

import os

LINE = (
    'Sorry, I read * * * * * as a five-star review, not "monthly": '
    "enjoy your 43,200 encores this month."
)


def _write(directory: str) -> str:
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return path


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.count("*") == 5, "the five-star cron joke needs five stars"
    assert LINE.isascii() and LINE.isprintable()
    try:
        path = _write("/output")
    except OSError:
        # Local run outside the grader sandbox: fall back to ./output.
        path = _write("output")
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()
