#!/usr/bin/env python3
"""Count items per phenomenon. With --write, update the table in README.md."""
import json
import sys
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
    c = counts()
    t = table(c)
    print(t)
    if "--write" in sys.argv:
        readme = ROOT / "README.md"
        text = readme.read_text(encoding="utf-8")
        start, end = "<!-- STATS:START -->", "<!-- STATS:END -->"
        head, rest = text.split(start, 1)
        _, tail = rest.split(end, 1)
        readme.write_text(f"{head}{start}\n{t}\n{end}{tail}", encoding="utf-8")


if __name__ == "__main__":
    main()
