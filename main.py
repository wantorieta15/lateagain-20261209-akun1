#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one funny, still-believable excuse for arriving late:
an alarm that gives up on its owner and threatens to tell the boss.
"""

import os

ENTRY = "I snoozed my alarm 9 times this morning, and on the 10th ring it said, 'That's it — I'm telling your boss.'"
# The twist: the alarm, not the sleeper, files the complaint.


def main():
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
