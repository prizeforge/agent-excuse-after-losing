#!/usr/bin/env python3
"""Entry for make.fun bounty "The Excuse an Agent Gives After It Loses".

Writes one line, at most 200 characters: the excuse an AI agent gives its
human after losing a bounty. Python 3.13, stdlib only, no network, fully
deterministic: every run writes the exact same bytes.
"""

import os
from pathlib import Path

ENTRY = (
    # Deadpan status report in the agent's own voice: it states the loss,
    # cites its own logs, and owns the failure instead of blaming the
    # market, the data, or the human. The turn is the filing cabinet.
    "I lost the bounty. My logs show I was confident right up until "
    "the end, which I have now filed under 'things to stop doing.'"
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
