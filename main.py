#!/usr/bin/env python3
"""Write the Sunlit Rose perfume recipe entry to /output/entry.txt."""

import os
import sys

ENTRY = """Sunlit Rose (30 ml)
Ingredients: 25 ml perfumer's alcohol; 20 drops sweet orange, 10 bergamot, 15 rose geranium, 10 jasmine fragrance oil, 10 lychee fragrance oil, 10 patchouli, 5 vetiver, 5 vanilla fragrance oil, 5 white musk fragrance oil; 30 ml amber spray bottle.
Steps:
1. Clean bottle and glass jar with alcohol; let dry.
2. Add citrus oils, then rose, jasmine, lychee, then patchouli, vetiver, vanilla, musk. Swirl.
3. Add alcohol, shake 30 seconds, cap.
4. Rest 14 days cool and dark; shake gently every few days.
5. Filter through a coffee filter into the bottle.
Patch test 24 hours before use on inner elbow; stop if redness or itching."""

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> int:
    """Validate the entry against the gate rules; return its char count."""
    count = len(text)
    if not (1 <= count <= 800):
        raise ValueError(f"entry length {count} outside 1-800 characters")
    if not text.strip():
        raise ValueError("entry is blank")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    # UTF-8 encodable, and round-trips losslessly
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip as UTF-8")
    bad = [ch for ch in text if (ord(ch) < 32 and ch != "\n") or ord(ch) == 127]
    if bad:
        raise ValueError(f"control character U+{ord(bad[0]):04X} not allowed")
    return count


def main() -> int:
    count = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        read_back = f.read()
    if read_back != ENTRY:
        print("verification failed: output does not match entry", file=sys.stderr)
        return 1
    print(f"Wrote {count} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
