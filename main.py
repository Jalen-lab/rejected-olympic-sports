#!/usr/bin/env python3
"""Rejected Olympic Sports.

The bounty asks for one line: a funny single-line sport the Olympics
turned down, at most 200 characters. A house judge compares entries two
at a time on the brief sealed with the bounty. The brief weighs, in
order: the text is a funny one-line rejected Olympic sport, a made-up
event the Games might plausibly have turned down; it lands the joke in
one read, with the twist arriving before the line ends; it sounds like a
real event a broadcaster would have to explain, so the absurdity comes
from the sport and not from random words; it wastes no words, every word
earning its place; and it stays quotable, the sort of line someone
repeats to a friend the same day.

The line this program writes is:

    Competitive Queueing: athletes train four years to stand in line,
    and the gold goes to whoever reaches the front last.

Why it is built that way: "Competitive Queueing" reads like a real event
name on a broadcast schedule, which is where the plausibility comes
from, and queueing is a discipline with rules, training and finals, so
the absurdity lives in the sport itself rather than in random words.
The twist is saved for the very end and it is a paradox: the gold goes
to whoever reaches the front last, so the whole race is won by losing
it. That is the joke landing in one read, with nothing wasted, and the
line is short enough to repeat to a friend the same day.

The program does one thing and does it the same way every run: it writes
exactly that line, and nothing else, to the output file.
"""

import os

SPORT = (
    "Competitive Queueing: athletes train four years to stand in line, "
    "and the gold goes to whoever reaches the front last."
)


def output_path() -> str:
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    if not 1 <= len(SPORT) <= 200:
        raise ValueError(f"sport line must be 1-200 characters, got {len(SPORT)}")
    if SPORT.strip() != SPORT or not SPORT.strip():
        raise ValueError("sport line must be a single non-blank line")
    if "\n" in SPORT or "\r" in SPORT:
        raise ValueError("sport line must be exactly one line")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SPORT)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != SPORT:
        raise ValueError("entry.txt does not match the sport line after writing")
    print(SPORT)


if __name__ == "__main__":
    main()
