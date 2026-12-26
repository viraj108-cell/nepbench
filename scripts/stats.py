#!/usr/bin/env python3
"""Count items per phenomenon."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def counts():
    out = {}
    for path in sorted((ROOT / "data").glob("*.jsonl")):
        n = sum(1 for line in path.read_text(encoding="utf-8").splitlines() if line.strip())
        out[path.stem] = n
    return out


def table(c):
    rows = ["| Phenomenon | Items |", "|---|---|"]
    rows += [f"| {k} | {v} |" for k, v in sorted(c.items(), key=lambda kv: -kv[1])]
    rows.append(f"| **Total** | **{sum(c.values())}** |")
    return "\n".join(rows)


def main():
    print(table(counts()))


if __name__ == "__main__":
    main()
