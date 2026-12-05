#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single short prediction (one exact price + one sentence of
reasoning) to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only, no network, deterministic.
"""

import os

# ENTRY holds the final tournament-winning prediction line: one exact price
# plus one sentence of reasoning, chosen from the writer's candidates.
ENTRY = "$43,200 \u2014 Bitcoin bounces modestly after RSI hit ~30 (oversold) and buyers defended the $40,833 low, reclaiming $42,000 after three daily closes fell from $58,935 to $45,500."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt for the judge.
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

if __name__ == "__main__":
    main()
