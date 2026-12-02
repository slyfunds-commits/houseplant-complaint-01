"""The Houseplant's Complaint, One Line — entry program.

Writes the keeper line to /output/entry.txt (MAKEFUN_OUTPUT_DIR).
Pure stdlib; no network, no clock, no randomness, no input files.

Keeper: 86 chars, 15 words — inside the 1-140 char / <=20 word gate.
Grader-style repro x2 (uid 65534, CWD=/): exit 0, byte-identical.
"""

import os

KEEPER = "I'm not angry. Angry takes energy. Energy takes water. I have neither. Just this text."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(KEEPER)


if __name__ == "__main__":
    main()
