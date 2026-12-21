#!/usr/bin/env python3
"""Validate every item in data/*.jsonl. Exits non-zero on any error."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ["id", "phenomenon", "good", "bad", "good_rom", "bad_rom",
            "translation", "contrast", "difficulty", "added"]
ALLOWED = set(REQUIRED) | {"notes", "disputed"}
HONORIFIC_WORDS = ["तपाईं", "तपाईँ", "हजुर", "तँ ", "तिमी"]
DEVANAGARI = re.compile(r"[\u0900-\u097F]")


def load_taxonomy():
    rows = {}
    for line in (ROOT / "TAXONOMY.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*([a-z_]+)\s*\|\s*([a-z]+)\s*\|", line)
        if m and m.group(1) != "phenomenon":
            rows[m.group(1)] = m.group(2)
    return rows


def main():
    taxonomy = load_taxonomy()
    errors, ids, pairs, total = [], set(), set(), 0
    for path in sorted((ROOT / "data").glob("*.jsonl")):
        phen = path.stem
        if phen not in taxonomy:
            errors.append(f"{path.name}: '{phen}' is not in TAXONOMY.md")
            continue
        prefix = taxonomy[phen]
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            where = f"{path.name}:{n}"
            try:
                item = json.loads(line)
            except json.JSONDecodeError as e:
                errors.append(f"{where}: bad JSON ({e})")
                continue
            total += 1
            missing = [k for k in REQUIRED if k not in item]
            extra = [k for k in item if k not in ALLOWED]
            if missing:
                errors.append(f"{where}: missing {missing}")
                continue
            if extra:
                errors.append(f"{where}: unknown fields {extra}")
            if item["phenomenon"] != phen:
                errors.append(f"{where}: phenomenon '{item['phenomenon']}' doesn't match file")
            if not re.fullmatch(rf"{prefix}-\d{{4}}", item["id"]):
                errors.append(f"{where}: id '{item['id']}' should look like {prefix}-0001")
            if item["id"] in ids:
                errors.append(f"{where}: duplicate id {item['id']}")
            ids.add(item["id"])
            if item["good"].strip() == item["bad"].strip():
                errors.append(f"{where}: good and bad are identical")
            for k in ("good", "bad"):
                if not DEVANAGARI.search(item[k]):
                    errors.append(f"{where}: {k} has no Devanagari")
                if not item[k].strip().endswith(("।", "?")):
                    errors.append(f"{where}: {k} should end with । or ?")
            key = (item["good"].strip(), item["bad"].strip())
            if key in pairs:
                errors.append(f"{where}: duplicate pair")
            pairs.add(key)
            if item["difficulty"] not in (1, 2, 3):
                errors.append(f"{where}: difficulty must be 1, 2 or 3")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(item["added"])):
                errors.append(f"{where}: added must be YYYY-MM-DD")
            text = item["good"] + " " + item["bad"] + " "
            if any(w in text for w in HONORIFIC_WORDS):
                errors.append(f"{where}: contains a 2nd-person honorific pronoun; honorific items are excluded for now")
    for e in errors:
        print("ERROR", e)
    print(f"{total} items checked, {len(errors)} errors")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
