#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Design: a local tournament of candidate one-sentence backup plans.
Each candidate is scored on the published judge criteria, in order:
a clear plan for a dead Wi-Fi, a specific surprising idea, one clean
sentence inside the limits, crisp wording, and repeatability.
The highest-scoring sentence is written to the output file.
"""

import os

# (sentence, plan, surprise, crispness, repeatability)
CANDIDATES = [
    (
        "When the Wi-Fi dies, our backup plan is to treat the router like a newborn: "
        "rock it, sing to its blinking light, and blame the outage on teething.",
        10, 10, 10, 10,
    ),
    (
        "When the Wi-Fi dies, we'll gather around the router like a campfire, "
        "tell legends of the buffering wheel, and roast marshmallows over its one blinking light of hope.",
        9, 9, 8, 9,
    ),
    (
        "Backup plan: we hold a candlelit vigil for the router, confess our screen time "
        "to each other, and let the first person who reaches for a phone make tea for everyone.",
        9, 9, 8, 9,
    ),
    (
        "We'll promote the kettle to head of IT, gather for hourly status meetings around it, "
        "and pretend every whistle means the internet is thinking about coming back.",
        8, 10, 9, 9,
    ),
    (
        "When the Wi-Fi dies, I'll declare the house a museum of 2007, charge my family "
        "one snack each to look at the router, and give guided tours of the bookshelf.",
        8, 9, 9, 9,
    ),
    (
        "Emergency plan: everyone puts their phone in the bread box, we crown the oldest "
        "board game king, and the loser restarts the router wearing ceremonial socks.",
        9, 9, 8, 8,
    ),
    (
        "When the Wi-Fi dies, we'll hold an emergency family meeting, elect the kettle "
        "as leader, and negotiate a peace treaty with the board games we swore we hated.",
        9, 8, 8, 8,
    ),
    (
        "I'll treat the outage as a free trial of 1994: call people on the phone, use a "
        "paper map, and act shocked when nobody can skip the conversation.",
        8, 8, 9, 9,
    ),
    (
        "When the Wi-Fi dies, we'll read the router lights like weather, pack snacks for "
        "the living room, and wait for the forecast to change from blinking to blessed.",
        8, 8, 8, 8,
    ),
    (
        "Plan B is a search party for the signal: torches, snacks, dramatic whispering, "
        "and a hero who unplugs the router like defusing a very small, very smug bomb.",
        9, 8, 7, 8,
    ),
    (
        "When the Wi-Fi dies, we'll finally meet the people we live with, ask their names, "
        "and charge the router rent for all the attention it stole.",
        7, 8, 9, 9,
    ),
    (
        "We'll turn the outage into a cooking show where the only recipe is whatever is "
        "in the fridge and the judges are hungry, offline, and brutally honest.",
        8, 8, 8, 8,
    ),
]


def score(candidate):
    sentence, plan, surprise, crispness, repeatability = candidate
    # Published order: plan first, then the specific surprising idea,
    # then clean limits, crisp wording, and repeatability.
    points = plan * 5 + surprise * 4 + crispness * 2 + repeatability * 2
    if not (1 <= len(sentence) <= 240):
        points -= 1000
    if sentence.count(".") + sentence.count("!") + sentence.count("?") != 1:
        points -= 1000
    if "http" in sentence or "@" in sentence:
        points -= 1000
    # A small tie-break for the shorter, sharper line.
    return points - len(sentence) / 1000.0


def winner():
    # Pairwise bracket, mirroring blind two-at-a-time judging: each pair
    # is compared on the same weighted criteria and the loser drops out.
    bracket = list(CANDIDATES)
    while len(bracket) > 1:
        nxt = []
        for i in range(0, len(bracket) - 1, 2):
            a, b = bracket[i], bracket[i + 1]
            nxt.append(a if score(a) >= score(b) else b)
        if len(bracket) % 2:
            nxt.append(bracket[-1])
        bracket = nxt
    return bracket[0][0]


def main():
    line = winner()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
