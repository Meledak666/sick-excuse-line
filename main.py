"""Sick-day excuse entry: one line to /output/entry.txt."""

import os

# The excuse itself is set in the edit that follows; this scaffold
# only handles the output contract.
EXCUSE = (
    "Can't come in today: at 6:12 I tried to unlock my front door with my "
    "office keycard, then apologized to the hallway plant for being late."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
