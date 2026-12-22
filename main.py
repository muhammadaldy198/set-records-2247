"""Write the drawdown call for the judge."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: Bitcoin "
    "fell 65% from its record; AI earnings set records instead."
)
OUTPUT = "/output/entry.txt"


def write_call():
    assert 1 <= len(CALL) <= 180
    # A record broken downward, records broken upward.
    fall_dir = os.path.dirname(OUTPUT)
    os.makedirs(fall_dir, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
