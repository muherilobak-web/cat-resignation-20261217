"""Emit the cat's one-line resignation, byte-identical on every run.

The wording is deliberately fixed: grading should judge the line
itself, never run-to-run variation, so nothing here reads the clock,
the network, or any random source.
"""

import os

ENTRY_FILENAME = "entry.txt"

ENTRY = (
    "Please accept my resignation as your cat: one voluntary lap visit "
    "in March does not constitute a lifetime affection contract."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
