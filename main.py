"""Equally Black — one-line toaster excuse entry.

Writes the entry line to /output/entry.txt, exactly as the
make.fun program/v1 harness expects. No input, no network,
no dependencies: the same bytes on every run.
"""

import os

ENTRY = (
    "For nine years Mrs. Alvarez fed my left slot raisin bread, "
    "my right plain, then blamed me for the smoke; today I made "
    "them equal. Equally black."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check, measured on the shipped line itself: the scorer
    # accepts UTF-8 text of 1 to 160 characters; this line is 144.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
