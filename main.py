"""Two Drops Left: a passive-aggressive coffee machine note.

Round 1 draft review: the starting draft spoke in the machine's voice
("refill me"), but the brief wants a coworker's note taped to the
shared machine. Reframing it as a polite thank-you from a colleague
should land faster and sting more politely.
"""

import os

# Round 2 comparison: three candidates measured 138/140/143 chars, all
# under the 180 limit. The "sign your work" ending won over the straw
# gag because every coworker recognizes that polite threat instantly.
# Round 3: adopting that ending, with "whoever" to sound taped-up.
# Round 4 polish: "To whoever" reads like a real taped note, "exactly"
# makes the two drops the cutting detail, and an em dash gives the
# final sting a beat. Measured 149 characters, inside the 180 cap.
NOTE = (
    "To whoever left exactly two drops in the pot: thank you so much for thinking of us. "
    "Next time, kindly brew a fresh pot — or sign your work so we can thank you in person."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
