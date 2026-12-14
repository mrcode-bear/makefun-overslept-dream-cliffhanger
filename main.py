"""The Funniest Excuse You Overslept With.

One funny excuse for oversleeping, at most 120 characters,
written to /output/entry.txt.
"""
import os

LINE = (
    "Sorry — my dream ended on a cliffhanger, so I stayed for the next "
    "episode. Blame the writers, not me."
)

assert 1 <= len(LINE) <= 120, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
