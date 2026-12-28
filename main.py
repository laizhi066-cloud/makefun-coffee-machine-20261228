"""A coffee machine with a memory and a grudge.

Friday's quick standup was neither quick nor standing,
and the machine kept the receipt in espresso counts.
"""

import os

LINE = (
    'Friday I made 43 espressos for a "quick standup"; it\'s '
    "Monday, so your cup queues behind my will to live."
)

LIMIT = 160


def validate(candidate):
    """The machine speaks once, briefly, without padding."""
    if candidate.strip() != candidate or "\n" in candidate:
        raise ValueError("line must be single and unpadded")
    if not candidate or len(candidate) > LIMIT:
        raise ValueError("line outside the allowed length")
    return candidate


def main():
    sentence = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")
    print("coffee machine:", len(sentence), "characters written")


if __name__ == "__main__":
    main()
