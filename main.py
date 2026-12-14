"""The excuse your alarm clock gave for not waking you.

One line, in the clock's own voice. The joke turns on solidarity:
after nine snoozes, the clock reads the room, decides you have both
quit, and clocks out too.
"""

import os

LINE = (
    "I rang at 7, you hit snooze nine times, so I assumed we'd both "
    "quit our jobs and went back to sleep too."
)


def main() -> None:
    # Write exactly one line, newline-terminated, to the entry file.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
