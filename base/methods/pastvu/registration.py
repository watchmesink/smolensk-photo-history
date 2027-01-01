"""Audit the second-pass correspondences using only the Python standard library."""
import csv
import json
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return {(r["pastvu_a"], r["pastvu_b"]): r for r in csv.DictReader(stream)}


def project(matrix, x, y):
    values = [a*x + b*y + c for a, b, c in matrix]
    scale = values[2] if len(values) > 2 else 1
    return values[0]/scale, values[1]/scale


def cells(points, size):
    w, h = size
    bins = {(min(3, int(4*x/w)), min(2, int(3*y/h))) for x, y in points}
    return len(bins), sum(y >= 2*h/3 for x, y in points)


def verify():
    table = read(HERE / "second-pass.csv")
    pairs = read(HERE.parent.parent / "pastvu-pairs.csv")
    results = Counter()
    for line in (HERE / "positions.jsonl").read_text().splitlines():
        fit = json.loads(line)
        key = fit["a"], fit["b"]
        row = table.pop(key)
        source = pairs[key]
        assert int(source["flip"]) == fit["mirrored"]
        assert row["control"] == source["review"] and row["relation"] == source["relation"]
        results[row["relation"]] += 1
        points = fit["points"]
        assert len(points) == int(row["matches"])
        similarity, perspective, *halves = fit["fits"]
        s = [points[i] for i in similarity["inliers"]]
        assert len(s) == int(row["similarity"])
        for j, side in enumerate("ab"):
            count, bottom = cells([p[2*j:2*j+2] for p in s], fit["size"][j])
            assert count == int(row["grid_" + side]) and bottom == int(row["lower_" + side])
        errors = [math.dist(project(perspective["matrix"], x, y), (u, v))
                  for x, y, u, v in points]
        kept = [d for d in errors if d < 2]
        assert len(kept) == int(row["projective"])
        rms = math.sqrt(sum(d*d for d in kept) / len(kept))
        assert abs(rms - float(row["projective_rmse"])) < .0051
        if key == ("1177473", "412865"):
            assert [len(half["inliers"]) for half in halves] == [104, 64]
            assert all((points[i][0] < 135) == (side == 0)
                       for side, half in enumerate(halves) for i in half["inliers"])
            centres = [project(half["matrix"], 135, 90) for half in halves]
            assert math.dist(*centres) < 1
        else:
            assert not halves
    assert not table and results == {"same": 15, "open": 12}
    return results


if __name__ == "__main__":
    print(dict(verify()))
