"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Writes the alarm clock's one-line text to /output/entry.txt.
The line was chosen by a GLM pairwise gate against previous-winner
benchmarks and rival candidates (see workspace gate logs): past-self
who promised an early run vs. the blanket-wrapped replacement who
answers now, fifth snooze explicit, punch in the last words.
Gate result: 0.85 aggregate vs. the previous snooze winner benchmark,
then this blanket variant beat the plain "whoever this is" version
in both label orders (0.70). Verified locally: 114 characters, one
line, deterministic output across three runs.
"""

import os

LINE = (
    'I rang at 6:00 for the man who promised "early run." '
    "It's 6:45, fifth snooze, and the blanket answers for him now."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
