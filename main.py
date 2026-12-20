"""The Funniest Text Your Dog Would Send You: entry.

A 2 a.m. heist briefing from the dog: the vacuum is asleep, the
trash is unguarded, the fridge is cracked -- bring thumbs.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "u up? vacuum's asleep, trash is unguarded, and i cracked "
    "the fridge. bring thumbs. this is not a drill."
)
MAX_CHARS = 120


def check(text: str) -> None:
    """Guard the one-line form the bounty asks for."""
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit {MAX_CHARS}")


def output_path() -> Path:
    """Resolve where entry.txt lands (harness dir or /output)."""
    base = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return base / "entry.txt"


def emit(text: str) -> Path:
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    # Atomic write: a killed run never leaves a half-written entry.
    tmp = dest.with_suffix(".txt.tmp")
    tmp.write_text(text + "\n", encoding="utf-8")
    os.replace(tmp, dest)
    return dest


def main() -> int:
    check(ENTRY)
    dest = emit(ENTRY)
    print(ENTRY)
    print(f"[{len(ENTRY)}/{MAX_CHARS} chars -> {dest}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
