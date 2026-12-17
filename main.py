"""Write the late-to-work excuse to /output/entry.txt.

One line under the 140-character cap, phrased the way you could actually
say it to a manager at the door.
"""

import os

ENTRY = (
    "Sorry I'm late: the bus and I were both on time this morning, just "
    "in opposite directions for eleven minutes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
