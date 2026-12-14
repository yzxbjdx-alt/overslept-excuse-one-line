"""Entry program for the make.fun one-liner contest.

The Funniest Excuse You Overslept With: this program writes a single
funny excuse for oversleeping to /output/entry.txt, where the contest
judge reads it.
"""

import os

ENTRY = (
    "Mrs. Chen's rooster retired Friday. Nobody told me. "
    "I have trusted that bird, not my alarm, for six years."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the entry line to the output file, creating its directory."""
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"Wrote entry ({len(ENTRY)} characters) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
