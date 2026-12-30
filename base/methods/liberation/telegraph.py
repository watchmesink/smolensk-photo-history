"""What part of P1333444 does each reproduction cover?

All observations are already included in ties.csv. Only NumPy is needed.
The x values are in the comparison grid of the PastVu reference. Negative
values or positions past 405 px would be beyond the reference image.
"""
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "construction"))
from reprints import read, solve, project, errors


def measure(name, height):
    points = np.array([[float(r[k]) for k in ("x_ref", "y_ref", "x_copy", "y_copy")]
                       for r in read(HERE, "ties.csv")
                       if r["reference"] == "P1333444" and r["copy"] == name])
    ref, other = points[:, :2], points[:, 2:]
    corners = np.array([[0, height / 2], [405, height / 2]])
    print(name, len(points), "distributed ties")
    for perspective in [False, True]:
        median, p90 = errors(points, perspective)
        matrix = solve(other, ref, perspective)
        left, right = project(matrix, corners)[:, 0]
        print("  %-10s midpoint edges %6.1f to %6.1f px, held-out median %.2f (p90 %.2f)" %
              ("projective" if perspective else "affine", left, right, median, p90))
    for side, mask in [("left", ref[:, 0] < 202.5), ("right", ref[:, 0] >= 202.5)]:
        subset = points[mask]
        # Fit an affine model for each half on its own. Score a different
        # point at each iteration, restricted to the same half.
        assert len(subset) >= 4
        median, p90 = errors(subset, False)
        print(f"  {side} half, {len(subset)} points, held-out median {median:.2f} (p90 {p90:.2f})")


if __name__ == "__main__":
    for row in read(HERE, "comparisons.csv"):
        if row["reference"] == "P1333444":
            measure(row["copy"], int(row["copy_height"]))
