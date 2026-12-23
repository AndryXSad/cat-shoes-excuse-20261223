"""One-line excuse: late because the cat sat on both shoes.

Candidates were drafted around the brief's specific details (warm
shoes, the stare, the missed meeting) and scored on how many of
those concrete, relatable beats each line lands, plus a joke turn
(tribute, rent, eviction). The winner stacks four beats in one
natural text to a boss: loafed on warm shoes, treats taken as
tribute, the slow blink, and still refusing to move for standup.
"""

import os

CANDIDATES = [
    "Sorry I'm late \u2014 my cat's loafed on both warm shoes, took two "
    "treats as tribute, slow-blinked at me, and still won't move for standup.",
    "Running late: my cat is asleep on both shoes like she pays rent, "
    "and moving her earns a stare that says my 9am is now her nap's problem.",
    "Sorry, I'm in hostage negotiations: my cat's asleep on both warm "
    "shoes, accepted two treats as tribute, and still won't move for standup.",
    "Sorry I'm late: my cat is loafing on my warm shoes, unblinking, "
    "like she pays rent \u2014 I promised I'd be early, she promised nothing.",
    "Sorry, my cat claimed both shoes as heated beds and is staring me "
    "down \u2014 I can't evict a tenant mid-nap, so I'll miss standup.",
]

# Concrete beats the brief rewards, plus joke-turn markers.
BEATS = (
    "warm shoes", "both shoes", "slow-blinked", "stare", "staring",
    "unblinking", "standup", "9am", "tribute", "pays rent", "evict",
    "hostage", "loafed", "loafing", "heated beds",
)


def score(line):
    lowered = line.lower()
    beats = sum(1 for beat in BEATS if beat in lowered)
    # Prefer a full line that still leaves headroom under the cap.
    return beats * 100 - abs(140 - len(line))


def main():
    valid = [c for c in CANDIDATES if 1 <= len(c) <= 159 and c.strip()]
    best = max(valid, key=score)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(best)


if __name__ == "__main__":
    main()
