#!/usr/bin/env python3
"""Bold 2027 Bitcoin AI Call — make.fun entry program.

Writes one bold, checkable prediction about Bitcoin and AI in 2027 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The entry is a single line of at most 180 characters, as the competition
requires. The program is fully deterministic: same input, same output,
no network, no randomness, no wall-clock dependence. Standard library only.
"""

import os
import sys

# The entry line. It names Bitcoin, AI and 2027, stakes a bold falsifiable
# claim (autonomous agents holding 420,000 BTC, 2% of supply, as working
# capital), and gives a concrete price threshold for the same date.
ENTRY_LINE = (
    "By Dec 2027, autonomous AI agents will hold 420,000 BTC "
    "(2% of supply) as working capital, and Bitcoin will trade "
    "above $250,000."
)

MAX_CHARS = 180


def main() -> int:
    line = ENTRY_LINE.strip()
    if not line:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            "error: entry is %d characters, over the %d limit"
            % (len(line), MAX_CHARS),
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    # Create the output directory if it does not exist yet (the grader
    # mounts /output, but a fresh temp directory may not exist).
    os.makedirs(output_dir, exist_ok=True)
    # Write the line with no trailing newline so the file holds exactly
    # the judged characters, then make it world-readable for the grader.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)
    # Read back and verify the file holds exactly the judged line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        print("error: entry.txt does not match the entry line", file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
