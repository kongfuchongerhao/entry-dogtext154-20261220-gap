"""The Funniest Text Your Dog Would Send You.

One line, sent at dog o'clock: the vacuum sleeps, the trash sits
unguarded, the fridge is cracked, and the only missing tool is
a pair of thumbs.
"""

import os
import sys
from pathlib import Path

LINE = "u up? vacuum's asleep, trash is unguarded, and i cracked the fridge. bring thumbs. this is not a drill."
LIMIT = 120


def validate(line: str) -> None:
    """Enforce the bounty form: one line, trimmed, within limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line")
    if line != line.strip():
        raise ValueError("entry must not carry edge whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"entry is {len(line)} chars, limit {LIMIT}")


def destination() -> Path:
    """Harness output dir when set, else /output."""
    root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return root / "entry.txt"


def deliver(line: str) -> Path:
    """Write entry.txt atomically so no run leaves a torn file."""
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = target.with_name(target.name + ".tmp")
    staging.write_text(line + "\n", encoding="utf-8")
    os.replace(staging, target)
    return target


def main() -> int:
    validate(LINE)
    written = deliver(LINE)
    print(LINE)
    print(f"[{len(LINE)}/{LIMIT} chars -> {written}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
