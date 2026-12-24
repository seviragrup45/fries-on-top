#!/usr/bin/env python3
"""Deterministic entry writer for 'The Resolution I Already Broke: One Funny Line'."""

from __future__ import annotations

import os
from pathlib import Path

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160

RESOLUTION_LINE = (
    "I resolved to run every morning. At 7:13 a.m. on January 1, "
    "I called an Uber home from mile 0.3 and tipped $10 for the silence."
)


def validate_entry(raw: str) -> str:
    """Normalize surrounding whitespace and enforce competition gate rules."""
    cleaned = raw.strip()
    assert cleaned and not cleaned.isspace(), "entry must not be empty or whitespace"
    assert "\n" not in cleaned and "\r" not in cleaned, "entry must be a single line"
    assert MIN_CHARS <= len(cleaned) <= MAX_CHARS, (
        f"entry length must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(cleaned)}"
    )
    encoded = cleaned.encode("utf-8")
    assert encoded.decode("utf-8") == cleaned, "entry must round-trip cleanly as UTF-8"
    return cleaned


def write_entry(output_dir: Path, entry: str) -> Path:
    """Create output_dir if missing and write entry.txt deterministically."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_FILENAME
    target.write_text(f"{entry}\n", encoding="utf-8", newline="\n")
    return target


def main() -> None:
    entry = validate_entry(RESOLUTION_LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    target = write_entry(out_dir, entry)
    print(f"wrote {target} ({len(entry)} chars)")


if __name__ == "__main__":
    main()
