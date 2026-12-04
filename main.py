#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — writes the entry to /output/entry.txt.

Pure Python stdlib, deterministic, no network.
"""

import os

ENTRY = """7-Day Desk-Break Plan (5 min/day, no equipment)
Day 1 — Neck: slow neck rolls, 5 each way, shoulders relaxed and down.
Day 2 — Eyes: look 20 feet away for 20 seconds, blink slowly 10 times.
Day 3 — Shoulders: roll shoulders back 10 times, squeeze shoulder blades 5 sec x5.
Day 4 — Spine: seated twist, hold 20 sec each side, breathe out slowly.
Day 5 — Hands: spread fingers wide, make fists, repeat 10 times, shake hands out.
Day 6 — Posture: sit tall, chin tuck 10 times, stand and reach arms overhead 30 sec.
Day 7 — Breathing: inhale 4 sec, hold 4, exhale 6, repeat 5 times, then walk around.
Stop if anything hurts — gentle range only, never force a stretch."""


def main():
    # Gate check: 1-1000 characters, not only whitespace.
    if not (1 <= len(ENTRY) + 1 <= 1000) or not ENTRY.strip():
        raise ValueError("entry must be 1-1000 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
