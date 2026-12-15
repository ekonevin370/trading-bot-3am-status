#!/usr/bin/env python3
"""Write the 3 AM trading bot status line entry to entry.txt."""
import os

ENTRY = "3:07 AM: position -18%, stop-loss untouched. I've renamed it 'long-term investment' in the sheet so we can both sleep."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside 1-140"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "read-back mismatch"
    print(f"wrote {len(written)} chars to {path} (verified)")
    print(written)


if __name__ == "__main__":
    main()
