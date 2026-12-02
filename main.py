"""Courier for the Planet Earth 1-star review entry.

Reads the review line from entry.txt beside this script, measures it
against the 159-character gate, prints a JSON verdict and, when the
line fits, lands a copy in the output folder named by MAKEFUN_OUTPUT_DIR.
"""
import json
import os
import sys
from pathlib import Path

MAX_CHARS = 159
FILE_NAME = "entry.txt"


def read_review() -> str:
    here = Path(__file__).resolve().parent
    for stripped in (here / FILE_NAME).read_text(encoding="utf-8").splitlines():
        if stripped.strip():
            return stripped.strip()
    return ""


def deliver(review: str) -> int:
    ok = 0 < len(review) <= MAX_CHARS
    print(json.dumps({"chars": len(review), "bytes": len(review.encode("utf-8")), "limit": MAX_CHARS, "valid": ok}))
    if not ok:
        return 1
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    target.mkdir(parents=True, exist_ok=True)
    (target / FILE_NAME).write_text(review, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(deliver(read_review()))
