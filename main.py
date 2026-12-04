"""SOL Tomorrow price call entry.

Writes a single short SOL price call (1-2 sentences, 1-300 chars) to
/output/entry.txt. Deterministic: the same fixed text every run.
Standard library only; no network access.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "SOL closes tomorrow at $68\u2013$70: it just reclaimed $66.84 "
    "(+1.6% today) with BTC holding its highs and SOL ETF inflows still "
    "net positive, so momentum favors a push toward $70. "
    "Wrong if SOL closes the day below $64.50 \u2014 that breaks the "
    "reclaim and flips the call bearish."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
