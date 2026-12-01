"""Count the journal events on this machine's hub, for the README "Dogfooded" line.

Prints the floored label (for example 13,000+). tests/test_site.py reads the number in README.md
and checks it never claims more events than the journal holds; the check is skipped when there is
no journal (CI). Run: python3 tools/dogfood_count.py [path/to/journal.jsonl]
"""
from __future__ import annotations

import os
import sys
from pathlib import Path


def journal_path() -> Path:
    home = Path(os.environ.get("AISYNC_HOME") or Path.home() / ".ai-sync")
    return home / "journal.jsonl"


def count_events(path: Path | None = None) -> int | None:
    p = path or journal_path()
    if not p.is_file():
        return None
    with p.open(encoding="utf-8") as f:
        return sum(1 for line in f if line.strip())


def floor_label(n: int) -> str:
    return f"{(n // 1000) * 1000:,}+"


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    n = count_events(Path(args[0]) if args else None)
    if n is None:
        print("no journal found", file=sys.stderr)
        return 1
    print(floor_label(n))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
