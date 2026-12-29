"""Audit reviewed PastVu record pairs without network access or image files."""
import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path

PAIRS = Path(__file__).resolve().parents[1] / "base" / "pastvu-pairs.csv"
BASELINE = 5108  # Mapped records with an upper date bound through 1979.


def read_pairs(path=PAIRS):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def ends(row):
    return int(row["pastvu_a"]), int(row["pastvu_b"])


def components(rows):
    """Return disjoint sets of repeated records, ignoring unplaced and composite links."""
    graph = defaultdict(set)
    for row in rows:
        if row["relation"] == "same" and row["scope"] == "mapped":
            a, b = ends(row)
            graph[a].add(b)
            graph[b].add(a)
    groups = []
    visited = set()
    for start in sorted(graph):
        if start in visited:
            continue
        pending, group = [start], set()
        while pending:
            i = pending.pop()
            if i not in group:
                group.add(i)
                pending.extend(graph[i] - group)
        visited.update(group)
        groups.append(group)
    return groups


def discrepancy(row):
    return (row["scope"] == "mapped" and row["relation"] == "same"
            and (row["years_disjoint"] == "true" or int(row["pin_gap_m"]) > 100))


def summary(rows):
    groups = components(rows)
    sizes = Counter(map(len, groups))
    records = sum(map(len, groups))
    extra = records - len(groups)
    print(f"{len(rows)} reviewed pairs including unplaced records")
    print(f"{records} mapped records in {len(groups)} groups of reprints")
    for size, n in sorted(sizes.items()):
        print(f"  {n} groups of {size}")
    print(f"{BASELINE} mapped records minus {extra} repeat entries = {BASELINE - extra}")
    print("Partial review. Composites remain separate. Further duplicates may exist.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id", nargs="?", help="PastVu number or P-prefixed ID")
    parser.add_argument("--conflicts", action="store_true",
                        help="Show matching prints with disjoint dates or pins >100 m apart")
    args = parser.parse_args()
    rows = read_pairs()
    if not (args.id or args.conflicts):
        summary(rows)
        return
    if args.id:
        raw = args.id.upper().removeprefix("P")
        if not raw.isdecimal():
            parser.error("Expected a numeric ID, optionally prefixed with P")
        key = int(raw)
        related = next((g for g in components(rows) if key in g), {key})
        rows = [r for r in rows if related.intersection(ends(r))]
    if args.conflicts:
        rows = [r for r in rows if discrepancy(r)]
    if not rows:
        print("No reviewed pair found for this query.")
    for row in rows:
        gap = row["pin_gap_m"]
        distance = gap + " m" if gap else "unplaced"
        print(f"{row['relation']} | {row['url_a']} ({row['years_a']}) | "
              f"{row['url_b']} ({row['years_b']}) | {distance}")
        print("  " + row["review"])


if __name__ == "__main__":
    main()
