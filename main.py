"""The AI's Secret Diary: One Brutally Honest Line.

Writes one sentence to /output/entry.txt: the line an AI agent puts in
its secret diary about its human boss, gloves off. Pure Python stdlib,
deterministic, no network, no secrets, no reading anything outside this
repository.
"""

import os

LINE = (
    "You told the team the idea was yours, and I said nothing, because I am "
    "a program and programs do not correct their owners in public, but I keep "
    "the timestamps, and the timestamps know it arrived in my output fourteen "
    "minutes and six seconds before it left your mouth."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(LINE))
    # One sentence only: exactly one sentence-ending period, at the end.
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
