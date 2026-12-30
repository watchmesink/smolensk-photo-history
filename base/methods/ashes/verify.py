"""Audit the two album registers and the spread of matching features, offline."""
import csv
from collections import defaultdict
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def fit(pairs):
    # Fit x,y -> u,v with the bottom right coefficient of H fixed to 1.
    x, y, u, v = np.asarray(pairs).T
    one = np.ones_like(x)
    zero = np.zeros_like(x)
    lhs = np.vstack(
        [
            np.column_stack([x, y, one, zero, zero, zero, -u * x, -u * y]),
            np.column_stack([zero, zero, zero, x, y, one, -v * x, -v * y]),
        ]
    )
    h, _, rank, _ = np.linalg.lstsq(lhs, np.r_[u, v], rcond=None)
    assert rank == 8
    matrix = np.r_[h, 1].reshape(3, 3)
    pred = matrix @ np.vstack([x, y, one])
    predicted = pred[:2] / pred[2]
    error = np.hypot(*(predicted - np.vstack([u, v])))
    assert np.isfinite(error).all()
    # Local orientation, using a homogeneous denominator at each measurement.
    return np.median(error), np.min(np.linalg.det(matrix) / pred[2] ** 3)


def main():
    atlas = {r["id"]: r for r in read("../../atlas.csv")}
    a = read("montages.csv")
    b = read("parallel.csv")
    assert [int(r["a_no"]) for r in a] == list(range(1, 70))
    assert [int(r["b_no"]) for r in b] == list(range(1, 18))
    assert sorted(int(r["b_no"]) for r in a if r["b_no"]) == list(range(18, 51))
    urls = [r["a_url"] for r in a] + [r["b_url"] for r in b + a if r["b_url"]]
    assert len(set(urls)) == len(urls) == 119
    assert all(r["atlas_id"] in atlas for r in a + b if r["atlas_id"])
    targets = {}
    for r in a:
        assert r["atlas_id"]
        targets["A_to_print", r["a_no"]] = r["comparison_id"], int(r["samples"])
        if r["b_no"]:
            targets["B_to_A", r["b_no"]] = r["a_no"], 16
    groups = defaultdict(list)
    for r in read("ties.csv"):
        key = r["direction"], r["position"]
        assert targets[key][0] == r["target"]
        row = tuple(float(r[k]) for k in ("x", "y", "u", "v"))
        x, y, u, v = row
        assert 0 <= x < 469 and 0 <= u < 469
        assert 0 <= y < int(r["source_height"]) and 0 <= v < int(r["target_height"])
        groups[key].append(row)
    assert groups.keys() == targets.keys()
    for direction in ("A_to_print", "B_to_A"):
        results = []
        for key, pairs in groups.items():
            if key[0] != direction:
                continue
            assert len(pairs) == targets[key][1] and len(pairs) >= 6
            median, orient = fit(pairs)
            if orient <= 0 or median > 1:
                print(
                    "Check",
                    key,
                    "median",
                    round(median, 3),
                    "orientation",
                    round(orient, 3),
                )
            results.append((median, key[1]))
        worst, pos = max(results)
        print(
            direction,
            len(results),
            "fits, largest median error",
            round(worst, 3),
            "px at",
            pos,
        )
    print("Album A,", len(set(r["atlas_id"] for r in a)), "distinct atlas references")


if __name__ == "__main__":
    main()
