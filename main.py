"""Entry for make.fun: The Funniest One-Line Text From Your Alarm Clock
After the Fifth Snooze.

The judging runtime reads /output/entry.txt, so this script writes the
one-line text there (with a trailing newline) instead of only printing it.
"""

import os


def build_entry() -> str:
    """Assemble the alarm clock's one-line text from its beats.

    The line escalates in three parts: a dry compliment for the fifth
    snooze, the practical consequences (a meeting in 20 minutes and a
    cold floor), and the callback to what the sleeper said last night.
    """
    opening = "Fifth snooze. Impressive. "
    consequences = "Your meeting starts in 20 minutes, the floor is cold, "
    callback = "and last night you called me 'future me's problem.'"
    return opening + consequences + callback


def main() -> None:
    """Write the entry text to the path the judges read."""
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
