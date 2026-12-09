"""Late Again: The One-Line Excuse-Off (Akun 1).

One sentence, 107 characters, inside the 1-140 gate. The joke turns
the alarm clock from a passive device into an active witness: nine
snoozes establish a believable lazy morning, then the tenth ring
flips the roles and the alarm threatens to report the sleeper to
the boss. Specific numbers plus a quoted threat keep it concrete
instead of generic.
"""

import os

EXCUSE = (
    "I snoozed my alarm 9 times this morning, and on the 10th ring "
    "it said, 'That's it \u2014 I'm telling your boss.'"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
