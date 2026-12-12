# Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0
"""Check declared dependencies and file scopes offline. Python 3.9+."""

import argparse
import json
from pathlib import Path
import re
import sys

FIELDS = set("id source task owner risk model limit after reads writes accept check".split())


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


def scope_items(items, label):
    if not isinstance(items, list) or not all(isinstance(s, str) for s in items):
        raise ValueError(f"{label}: expected list of paths")
    paths = set()
    for item in items:
        parts = item.split("/")
        if (any(p in ("", ".", "..") or p.strip() != p for p in parts)
                or any(ch in item for ch in ('\\', ':', '*', '?', '[', ']', '\x00'))):
            raise ValueError(f"{label}: use literal relative paths ({item!r})")
        key = item.casefold()
        if key in paths:
            raise ValueError(f"{label}: repeated path ({item})")
        paths.add(key)
    return paths


def overlap(left, right):
    for a in sorted(left):
        for b in sorted(right):
            if a == b or a.startswith(b + "/") or b.startswith(a + "/"):
                return a
    return None


def validate(data):
    if not isinstance(data, dict) or set(data) != {"parallelism", "chunks"}:
        raise ValueError("expected parallelism and chunks")
    cap, chunks = data["parallelism"], data["chunks"]
    if type(cap) is not int or cap < 1:
        raise ValueError("parallelism must be a positive integer")
    if not isinstance(chunks, list) or not 1 <= len(chunks) <= 100:
        raise ValueError("expected 1 to 100 chunks")
    deps, scopes = {}, {}
    for i, row in enumerate(chunks, start=1):
        if not isinstance(row, dict) or set(row) != FIELDS:
            raise ValueError(f"chunk #{i}: expected {sorted(FIELDS)}")
        for field in sorted(FIELDS - {"after", "reads", "writes", "limit"}):
            if not isinstance(row[field], str) or not row[field].strip():
                raise ValueError(f"chunk #{i}: missing text for {field}")
        code = row["id"]
        if not re.fullmatch(r"[A-Z][A-Z0-9_-]{0,31}", code) or code in deps:
            raise ValueError(f"invalid or duplicate id: {code}")
        if type(row["limit"]) is not int or row["limit"] <= 0:
            raise ValueError(f"{code}: limit must be a positive integer")
        after = row["after"]
        if (not isinstance(after, list) or not all(isinstance(x, str) for x in after)
                or len(set(after)) != len(after) or code in after):
            raise ValueError(f"{code}: invalid after list")
        deps[code] = set(after)
        read = scope_items(row["reads"], code + ".reads")
        write = scope_items(row["writes"], code + ".writes")
        if not read and not write:
            raise ValueError(f"{code}: empty scope")
        scopes[code] = read, write
    for code, parents in deps.items():
        unknown = parents - set(deps)
        if unknown:
            raise ValueError(f"{code}: unknown dependencies {sorted(unknown)}")

    ancestors = {}
    batches = []
    while len(ancestors) < len(deps):
        ready = [c for c in deps if c not in ancestors and deps[c] <= ancestors.keys()]
        if not ready:
            raise ValueError(f"cycle blocks {sorted(deps.keys() - ancestors.keys())}")
        for start in range(0, len(ready), cap):
            batches.append(ready[start:start + cap])
        for code in ready:
            ancestors[code] = deps[code].union(*(ancestors[x] for x in deps[code]))

    # An implicit order from the current cap does not replace a dependency.
    for i, a in enumerate(deps):
        ra, wa = scopes[a]
        for b in list(deps)[i + 1:]:
            if a in ancestors[b] or b in ancestors[a]:
                continue
            rb, wb = scopes[b]
            clash = overlap(wa, rb | wb) or overlap(wb, ra)
            if clash:
                raise ValueError(f"{a} / {b}: unordered scope conflict at {clash}")
    return batches


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="path to a matrix JSON file")
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8-sig"),
                          object_pairs_hook=unique_keys)
        batches = validate(data)
    except (OSError, ValueError, RecursionError) as err:
        print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("OK")
    for i, group in enumerate(batches, 1):
        print(f"{i:02}: {' + '.join(group)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
