"""Write one router confession line to the entry file.

A grudge only this router could hold: the joke network name from
2019, avenged nightly at the exact movie climax. Deadpan, one
sentence, understood in two seconds.
"""

import os

CONFESSION = "I die at the movie climax because you named me 'Pretty Fly for a Wi-Fi' in 2019 "
GRUDGE = "and I have never forgiven you."
# 110 characters, one sentence: inside the 280 cap.
LINE = CONFESSION + GRUDGE


def main() -> None:
    """Write the single line, with no trailing newline."""
    # Both grader runs must write identical bytes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
