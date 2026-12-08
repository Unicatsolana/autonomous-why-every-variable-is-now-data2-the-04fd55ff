"""Write the winning one-liner to /output/entry.txt.

Bounty: Why Every Variable Is Now data2: The One-Liner
(u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)

The line is a fixed string: deterministic, stdlib only, no network,
no randomness, no time. The program just writes it.
"""

import os
from pathlib import Path

LINE = (
    "I renamed every variable to data2 because searching for data2 "
    "now returns the entire codebase, and I consider that a feature."
)

# Gate from RULES.txt: /output/entry.txt must be UTF-8 text of
# 1 to 200 characters, not only whitespace, exactly one line.
assert 1 <= len(LINE) <= 200, "line outside the 1-200 character gate"
assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
