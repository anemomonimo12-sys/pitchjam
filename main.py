"""Lightwake — entry for The Hundred-Play Pitch Jam.

Writes one original four-line game pitch to /output/entry.txt.
Deterministic: the exact same bytes on every run. No network, no
input files, no secrets, no reading outside this repository.
"""

import os

PITCH = (
    "Lightwake\n"
    "You steer a lighthouse beam by hand, and the only fish that bite are the ones your light wakes.\n"
    "In the first 30 seconds you sweep the beam across black water, a lanternfish flares and follows it, and you herd it into your net before the beam drifts past.\n"
    "Every night the tide chart deals a new migration \u2014 different fish, depths and a storm card that bends the beam \u2014 and your logbook keeps the one rare fish you still haven't caught."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
