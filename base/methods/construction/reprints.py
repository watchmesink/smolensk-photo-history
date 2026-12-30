"""Cross-check the interwar and liberation series offline with NumPy."""
import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "kalinin"))
from compare import project, solve  # noqa: E402


def read(path, name):
    with (path / name).open(encoding="utf-8") as file:
        return list(csv.DictReader(file))


def errors(matches, perspective):
    """Leave one tie out, then predict its location in the reference print."""
    pts = np.array(matches, float)
    ref = pts[:, :2]
    copy = pts[:, 2:]
    ref = ref - ref.mean(axis=0)
    copy = copy - copy.mean(axis=0)
    residual = []
    for i in range(len(pts)):
        use = np.arange(len(pts)) != i
        h = solve(copy[use], ref[use], perspective)
        residual.append(np.linalg.norm(project(h, copy[i:i + 1])[0] - ref[i]))
    return np.percentile(residual, [50, 90])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--series", choices=("construction", "liberation"), default="construction")
    path = HERE.parent / parser.parse_args().series
    by_pair = defaultdict(list)
    for row in read(path, "ties.csv"):
        key = row["reference"], row["copy"]
        by_pair[key].append([row[k] for k in ("x_ref", "y_ref", "x_copy", "y_copy")])
    data = read(path, "comparisons.csv")
    print("Topic      Reference      Copy         Ties  Affine p50/p90  Projective p50/p90")
    summary = []
    for row in data:
        a, b = row["reference"], row["copy"]
        points = by_pair.pop((a, b))
        val = [*errors(points, False), *errors(points, True)]
        summary.append(val)
        print(f"{row['topic'][4:]:10} {a:14} {b:13} {len(points):3}",
              "  ".join(f"{z:6.2f}" for z in val))
    if by_pair:
        raise ValueError(f"Unknown comparisons: {list(by_pair)}")
    print("Pairs", len(data), "References", len({row["reference"] for row in data}))
    for agg in (np.median, np.max):
        print(agg.__name__, " ".join(f"{z:.2f}" for z in agg(summary, axis=0)))


if __name__ == "__main__":
    main()
