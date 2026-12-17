#!/usr/bin/env python3
"""Write one smart-fridge group-chat message to the output file."""

import os

LINE = (
    "Family group chat, night-shift report from your fridge: fourth "
    "opening at 2 AM, and the leftover chicken still hasn't grown "
    "legs and walked to you."
)


def main() -> None:
    # Prefer the shared output location; fall back to a local folder.
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            return
        except OSError:
            continue
    raise SystemExit("Could not write entry.txt to any output directory.")


if __name__ == "__main__":
    main()
