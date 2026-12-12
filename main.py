"""Write the expired-session line to /output/entry.txt.

The premise: two hours in a queue, and the session dies exactly at the
front of the line. The notice keeps the login command up front, spends
its middle on the wait that was just thrown away, and lands the sting
on the final words: the back of the queue is that way.
"""

import os

# Three beats, in order: the login command, the two hours just thrown
# away at the front of the queue, and the sting on the final words.
COMMAND = "Log in again."
WAIT = "Two hours in the queue, and your session expired at the front of the line"
STING = "the back is that way."
LINE = f"{COMMAND} {WAIT} — {STING}"


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry line must fit the 199-character gate"
    assert "\n" not in LINE, "entry must be exactly one line"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
