#!/usr/bin/env python3
"""Emit the 3 AM trading-bot status entry and verify it on disk."""
import os
from pathlib import Path

ENTRY = "3:07 AM: position -18%, stop-loss untouched. I've renamed it 'long-term investment' in the sheet so we can both sleep."


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    assert target.read_text(encoding="utf-8") == ENTRY
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
