"""SOL Tomorrow price call entry.

Writes a single short SOL price call (1-2 sentences, 1-300 chars) to
/output/entry.txt (or to $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set).
Deterministic: the same fixed text every run, with no randomness,
timestamps, or external inputs influencing the output.

The call itself is intentionally static — it captures one specific
market view for tomorrow's SOL close rather than computing a live
forecast. Standard library only; no network access.
"""

import os
from pathlib import Path

# Call structure: a target closing range for tomorrow, the evidence
# behind it (recent reclaim, BTC context, and ETF flows), followed by
# an explicit invalidation level that would flip the view bearish.
ENTRY_TEXT = (
    "SOL closes tomorrow at $68\u2013$70: it just reclaimed $66.84 "
    "(+1.6% today) with BTC holding its highs and SOL ETF inflows still "
    "net positive, so momentum favors a push toward $70. "
    "Wrong if SOL closes the day below $64.50 \u2014 that breaks the "
    "reclaim and flips the call bearish."
)


def get_output_path() -> Path:
    """Resolve the entry file path, honouring the OUTPUT_DIR override."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    entry_path = get_output_path()
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
