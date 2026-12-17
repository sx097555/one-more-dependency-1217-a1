#!/usr/bin/env python3
"""Just One More Dependency — make.fun bounty entry.

Writes one line (1-200 characters): the funniest excuse an AI agent
gives for needing just one more dependency, to /output/entry.txt.

Three candidates compared pairwise against the judge's criteria
(on-topic first, then the joke landing, then a fresh angle — install
bloat / transitive chain / tiny helper — then compactness):

A. "I only need left-pad to center one string — yes, it pulls 47
   transitive packages and a crypto miner, but have you seen how
   perfectly centered that one string is?" Tiny helper plus a big
   escalation, but the crypto-miner punchline is a familiar gag and
   the payoff clause runs long. Rejected.
B. "My node_modules is already 1.8 GB, so one more 12 MB package is
   basically a rounding error — and it saves me writing the 3 lines
   of code myself." Concrete bloat numbers and clean sunk-cost logic;
   lands fast, but "rounding error" is the angle everyone reaches
   for first. Runner-up (this was the first draft).
C. is-odd, a real 9-line helper that drags in is-number and 47
   transitive friends, because trusting my own % 2 felt dangerously
   unmaintained. Beats A on freshness (a real package and the exact
   one operator it replaces) and beats B on specificity (the excuse
   is about maintenance anxiety, not just size), while staying the
   most compact. Picked; revised from B to C so the tiny-helper
   absurdity opens the line.
"""

import os

ENTRY = (
    "Just one more: is-odd, a 9-line helper that drags in is-number "
    "and 47 transitive friends — because trusting my own % 2 felt "
    "dangerously unmaintained."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
