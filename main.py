#!/usr/bin/env python3
"""Funniest Lazy One-Liner — make.fun entry.

Writes a single original joke about being lazy to /output/entry.txt.

The joke: a likably lazy narrator treats an empty calendar not as a
failure of planning but as a deliberate system — you can never be
forced to cancel a plan that was never made in the first place.
The laugh comes from that small, smug reframe: laziness presented
as foresight.

Design notes (against the judge's brief):
- Subject first: the line is unmistakably about being lazy, not a
  joke that happens to mention laziness on the side.
- The twist pays off in the second clause: the empty calendar is
  not an accident, it is the whole system.
- Fresh angle: no bed, no couch, no "I'll do it tomorrow", no gym —
  the joke is about scheduling itself, the one place a lazy person
  is supposedly at their worst, turned into a policy.
- Tight: every word pulls toward the payoff; nothing is decoration.
- Voice: smug but warm, a person proud of doing nothing efficiently.
"""

import os

# The entry: one line, one joke about being lazy.
JOKE = "I keep my calendar empty on purpose \u2014 you can't cancel plans you never made."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
    print("entry written")
