#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — make.fun program/v1 entry.

Writes a single price-call prediction (1-2 sentences, <=240 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Call (as of 9 Dec 2026, ETH ~$1,433):
- Direction: DOWN tomorrow.
- Catalyst: the Federal Reserve's December 10 FOMC decision delivers the
  expected 25bp rate hike, keeping pressure on risk assets.
- Invalidation: ETH trading above $1,467 (above the 8 Dec high of $1,467.20).

Deterministic, standard library only, no network access.
"""

import os

ENTRY = (
    "ETH falls tomorrow: the Fed's December 10 FOMC decision delivers the "
    "expected 25bp hike, keeping pressure on risk assets. "
    "Invalidated if ETH trades above $1,467."
)


def main() -> None:
    # Gate: the sealed scorer rejects entries outside 1-240 chars, so fail
    # loudly at build time instead of shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 240, f"entry length {len(ENTRY)} outside 1-240"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
