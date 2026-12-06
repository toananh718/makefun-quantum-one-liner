"""Quantum One-Liner Sprint — make.fun entry.

Schrödinger's cat applies for a job, and the joke is the paperwork:
the résumé claims it is both employed and unemployed at once, and
HR is too scared to open the box and collapse the answer. The cat
never confirms anything — that is the whole point of the bit.

Writes the one-liner to /output/entry.txt.
"""

import os

LINE = (
    "Schrödinger's cat applied for a job here: the résumé says it is "
    "both employed and unemployed, and HR is too scared to open the box."
)

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def save_line(text: str) -> str:
    """Write the line to the output file and return it."""
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


if __name__ == "__main__":
    print(save_line(LINE))
