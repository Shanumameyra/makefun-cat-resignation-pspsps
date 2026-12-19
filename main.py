"""The Cat's One-Line Resignation Letter — make.fun entry.

Writes a single formal resignation line (at most 25 words) from a
house cat to its human, to /output/entry.txt as the gate requires.
"""

import os

LINE = (
    "Effective immediately, I resign: you named me Biscuit, summoned me "
    "with \u201cpspsps,\u201d then acted betrayed when I quietly "
    "outsourced affection to the neighbor."
)

# The gate: one line, at most 25 words, 1-200 UTF-8 characters.
assert "\n" not in LINE
assert len(LINE.split()) <= 25, len(LINE.split())
assert 1 <= len(LINE) <= 200, len(LINE)


def main() -> None:
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local dry-runs may not be able to write to /output; the grader can.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
