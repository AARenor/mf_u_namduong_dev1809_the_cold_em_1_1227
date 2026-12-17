"""Write one cold-email subject-line formula for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Formula: Your {page} {concrete flaw} — {what it costs}. Example: Your checkout asks for a fax number — 3 in 10 buyers quit right there."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    destination = Path(output_dir())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
