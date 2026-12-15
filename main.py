"""Late Today v2: queue, tip jar, no owner.

Deterministic single line: no randomness, clock, network, or input.
Evolution of v1: same two bags and clocks, concrete visual ending.
106 bytes, inside the 1-200 character gate.
Packaging revision: output proof re-verified in empty directories,
entry text unchanged byte for byte.
"""

import os
from pathlib import Path

EXCUSE = (
    "I watched a stranger's 2 bags at 9:58 for one minute; "
    "by 10:40 there was a queue, a tip jar, and no owner."
)


def main():
    line = " ".join(EXCUSE.split())
    assert 1 <= len(line) <= 200
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
