"""One-Line Memecoin Pitch: DOORSTOP.

Writes a single one-line memecoin pitch (name + one-sentence pitch)
to entry.txt in the output directory.

Deterministic: no randomness, no time, no network, no environment
dependence beyond MAKEFUN_OUTPUT_DIR. Python 3.13 standard library
only.
"""

import os
from pathlib import Path

# The entry: one memecoin name plus a one-sentence pitch, 1-160 chars,
# written with no trailing newline.
ENTRY = (
    "DOORSTOP ($DOORSTOP): the first memecoin backed 1:1 by the very "
    "door it holds open, and the only coin whose whitepaper is also a draft."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    # write_text writes ENTRY exactly; no trailing newline is added.
    (out_path / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
