#!/usr/bin/env python3
"""Fix Human Sleep: Funniest Patch Note (round 2 resubmit) — make.fun entry.

Writes the one-line patch note announcing that human sleep has been
fixed, to /output/entry.txt. Deterministic: the same line every run.
The line is validated before writing so a malformed entry fails fast.
"""

import os
import sys

# Patch note: sleep talking is now encrypted, so the bedroom keeps
# last night's secrets — sleep is fixed.


def validate_line(line: str) -> None:
    """Gate: the entry must be one non-blank line of 1-160 characters.

    Fails loudly (non-zero exit) so a bad line never ships silently.
    """
    if not line or not line.strip():
        print("ERROR: entry line is empty or whitespace-only", file=sys.stderr)
        sys.exit(1)
    if "\n" in line or "\r" in line:
        print("ERROR: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if len(line) > 160:
        print(f"ERROR: entry is {len(line)} chars, over the 160-char limit",
              file=sys.stderr)
        sys.exit(1)

LINE = (
    "Fixed: sleep talking is now end-to-end encrypted; last night's "
    "confession about the neighbour's Wi-Fi password stays in the bedroom."
)

OUTPUT_NAME = "entry.txt"


def main() -> None:
    validate_line(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    output_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
