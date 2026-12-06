"""The Hundred-Play Pitch Jam - entry generator.

Writes a deterministic 4-line game pitch to /output/entry.txt.
Standard library only. No network, no randomness, no clock, so the
output is byte-identical on every run.
"""

import os

ENTRY = (
    "Name: Secondhand Powers\n"
    "Hook: You run the only pawn shop that buys and sells secondhand "
    "superpowers, and every power on your shelf once belonged to someone "
    "who regretted owning it.\n"
    "Core loop: A customer walks in with one problem and one budget, and "
    "in thirty seconds you pick one power from the shelf and pitch it as "
    "the fix before they walk out.\n"
    "Why replay: Every run restocks the shelf with 12 different powers "
    "from a deck of 100 and brings customers with new predicaments, so the "
    "same power can save the day in one run and backfire in the next: "
    "super-hearing helps a detective eavesdrop on a suspect, but ruins a "
    "librarian who hears every whisper.\n"
)


def main():
    os.makedirs("/output", mode=0o755, exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
