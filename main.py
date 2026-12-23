"""Emit the keyed-lightly call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "Bitcoin rescue keys run 56 bytes; "
    "AI keyed lightly."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Keys heavy, keyed lightly.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
