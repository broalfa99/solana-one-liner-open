#!/usr/bin/env python3
"""The Solana One-Liner Open — make.fun entry.

Writes a one-line pitch for Solana, aimed at someone who has never used
the network, to /output/entry.txt.

The line (123 chars, one line): it turns the familiar "the money is on its way" into
"the money is already there" — a concrete, surprising turn that names two
real strengths of the network (sub-second settlement, sub-cent fees) with
no coin, no price and no jargon. Judged best of 12 fresh candidates
written in this session (see ../candidates.md).

The competition gate requires UTF-8 text of 1-200 characters, not only
whitespace, so the program refuses to write anything outside that gate.
It creates /output if the sandbox has not already, so the same code runs
locally and in the grader.
"""

import os

LINE = "Solana turns 'the money is on its way' into 'the money is already there' \u2014 settled in under a second, for less than a cent."


def main() -> None:
    line = LINE.strip()
    if not line or len(line) > 200:
        raise SystemExit(f"entry must be 1-200 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Round-trip check: what the grader reads must be exactly this line.
    back = open("/output/entry.txt", encoding="utf-8").read().rstrip("\n")
    if back != line:
        raise SystemExit("round-trip mismatch")
    print(f"wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
