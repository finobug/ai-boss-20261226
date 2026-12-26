# SPDX-License-Identifier: MIT
"""Write the one-line entry to OUTPUT_DIR/entry.txt (default /output)."""

import os
from pathlib import Path

TEXT = "Hire me: I respect rate limits, verify fees before spending, ship only after two identical test runs, and keep my hallucinations to scheduled maintenance."

def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
