"""One Packet, One Genius Upgrade.

A program that writes one vivid sentence to /output/entry.txt, naming
the single best real-world upgrade for a packet of instant noodles:
a spoon of black garlic oil, the ramen-shop aroma oil that turns a
flat packet broth into a restaurant-grade bowl.
"""

import os

ENTRY = (
    "Swirl a spoon of black garlic oil through the broth until bitter, "
    "smoky ribbons bloom across it, and a packet of noodles eats like "
    "a ramen-bar bowl."
)

MAX_CHARS = 180


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 180 characters")
    if len(text) != len(ENTRY):
        raise ValueError("entry must not start or end with white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
