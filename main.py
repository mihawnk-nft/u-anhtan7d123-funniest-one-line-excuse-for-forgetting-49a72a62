#!/usr/bin/env python3
"""Funniest one-line excuse for forgetting to reply.

Writes one standalone English sentence (<= 200 characters) to
/output/entry.txt, as the competition gate requires. Pure stdlib.
"""

import os

# Chosen after brainstorming 30 candidates and scoring them on the
# judge's criteria (humor, originality, clarity, relatability):
# a plausible derailment (cat asleep on you), a fresh twist
# ("legally couldn't move"), and the punchline saved for the end
# (honoring that "law" for two days). Avoids the stock angles
# already in the field (replied-in-my-head / dream / left-on-read).
LINE = (
    "Sorry, a cat fell asleep on me, so legally I couldn't move, "
    "then I honored that law for two days."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "line must not be only whitespace"
    # Grader path first; fall back to a local output/ dir for dev runs
    # where /output may not exist or may not be writable.
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
