#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Hitting Snooze entry.

Writes one line: the excuse. The blame lands entirely on the
alarm -- it came in rude, so it has been given nine minutes
(the real snooze interval) to go away, reflect, and come back
with a better attitude. You are not the one sent back to bed;
it is. Deterministic, standard library only.
"""
import os
import sys

# Revised from a looser draft ("My alarm woke me up with an
# attitude, so I gave it nine minutes to fix it."): "came in
# rude" is how a person actually describes being woken badly,
# and "come back with a better attitude" makes the alarm the
# one who has to go away and return improved -- "fix it" left
# vague what "it" was and let the alarm off too easily.
LINE = (
    "My alarm came in rude, so I gave it nine minutes "
    "to come back with a better attitude."
)


def main() -> None:
    # Gate self-check: one line, 1-120 characters, not blank.
    assert 1 <= len(LINE) <= 120 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
