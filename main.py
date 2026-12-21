"""Santa's Late Delivery Excuse.

Writes Santa's one-line excuse to /output/entry.txt.

The gag runs on cat logic taken completely seriously. One hidden
reindeer bell is a prank; hiding the other seven so the first one
would not be lonely is a whole moral system, and Santa — warm,
frazzled, standing at the door with a parcel nobody expected — has
clearly lost the argument with an animal a fortieth of his size.
"We're negotiating" is the deadpan surrender: the bells are not
lost, they are hostages to feline companionship, and the man who
crosses the world in a night is stuck bargaining in a hallway.
The number does the quiet work — one bell, then seven more, eight
reindeer silenced — so the scale of the defeat lands without a
word of explanation. 125 characters, one line, deterministic.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 your cat hid one reindeer bell, then hid "
    "the other seven so the first wouldn't be lonely. We're negotiating."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 140:
        raise ValueError(f"excuse must be 1-140 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if text != text.strip():
        raise ValueError("excuse must not have leading/trailing whitespace")
    if not text.strip():
        raise ValueError("excuse must not be only whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("excuse must not contain control characters")
    text.encode("utf-8")  # must be encodable as UTF-8


def main() -> None:
    validate(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
