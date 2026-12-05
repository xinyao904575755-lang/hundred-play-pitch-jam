#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes one original four-line game pitch to /output/entry.txt:
Name, Hook (one sentence), Core loop (the first 30 seconds) and
Why replay (what makes every run different).
"""

import os

PITCH = (
    "Name: Last Call at the Monster Bookshop\n"
    "Hook: You run a bookshop that opens at midnight for monsters, and every "
    "customer growls for exactly one book before their patience runs out.\n"
    "Core loop: In the first 30 seconds you grab the growled-for title off "
    "the shelves, stamp it, and hand it over while the queue behind it "
    "mutters, taps its claws, and starts to leave.\n"
    "Why replay: Every night shuffles the shop layout, the customers, and "
    "their impossible requests, and regulars return with new grudges, new "
    "genres, and tips that unlock weirder shelves, so no two shifts ever "
    "play the same.\n"
)


def main() -> None:
    # Self-check the pitch against the competition's hard limits before
    # writing it out: exactly four lines, at most 120 words, at most
    # 800 characters.
    lines = PITCH.strip("\n").split("\n")
    assert len(lines) == 4, f"expected 4 lines, got {len(lines)}"
    assert len(PITCH.split()) <= 120, "pitch exceeds 120 words"
    assert len(PITCH) <= 800, "pitch exceeds 800 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(f"Wrote {len(PITCH)} characters to {path}")


if __name__ == "__main__":
    main()
