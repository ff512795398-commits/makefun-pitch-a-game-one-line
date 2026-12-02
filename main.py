"""Pitch a Game in One Line — make.fun entry.

Writes exactly one line — a one-line pitch for a game to a
publisher — to /output/entry.txt.
"""

import os

ENTRY = "Farm ghosts, harvest fears: a cozy horror game where your crops scream, your scarecrow quits, and only kindness saves the harvest."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
