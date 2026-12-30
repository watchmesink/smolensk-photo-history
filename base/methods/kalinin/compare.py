"""Compare the two join regions in the Kalinin plant panorama, offline.

Needs NumPy. Reference coordinates use the 600 by 384 October view. The
CSV contains a sparse set of correspondences, with no image data.
"""
import csv
from pathlib import Path
import numpy as np


def solve(source, destination, perspective):
    """Least squares affine map or homography in centered coordinates."""
    matrix, target = [], []
    for (x, y), (a, b) in zip(source, destination):
        matrix += [
            [x, y, 1, 0, 0, 0, -a * x, -a * y],
            [0, 0, 0, x, y, 1, -b * x, -b * y],
        ]
        target.extend([a, b])
    n = 8 if perspective else 6
    coefficients, _, rank, _ = np.linalg.lstsq(
        np.array(matrix)[:, :n], target, rcond=None
    )
    if rank < n:
        raise ValueError("Insufficient independent points")
    return np.r_[coefficients, np.zeros(8 - n), 1.0].reshape(3, 3)


def project(transform, points):
    v = np.c_[points, np.ones(len(points))] @ transform.T
    return v[:, :2] / v[:, 2, None]


def compare(points, center):
    # All errors are in pixels of the October print, irrespective of scale.
    oct_view = points[:, :2] - (299.5, 191.5)
    printed = points[:, 2:] - center
    n = len(points)
    errors = []
    for perspective in [False, True]:
        distances = []
        for i in range(n):
            keep = np.arange(n) != i
            h = solve(printed[keep], oct_view[keep], perspective)
            prediction = project(h, printed[i : i + 1])[0]
            distances.append(np.linalg.norm(prediction - oct_view[i]))
        errors.append(np.percentile(distances, [50, 90]))
    direct = solve(printed, oct_view, True)
    projected = project(direct, np.array([[0, 0]]))[0] + (299.5, 191.5)
    # A homography changes local area scale by det(H) / denominator**3.
    # Take the square root to report a geometric mean linear scale.
    full = solve(oct_view, printed, True)
    lo, hi = np.percentile(oct_view[:, 0], [10, 90])
    cy = np.median(oct_view[:, 1])
    denom = np.array([lo, hi]) * full[2, 0] + cy * full[2, 1] + 1
    if np.min(denom) <= 0:
        raise ValueError("Unstable projection")
    scale = (denom[0] / denom[1]) ** 1.5
    return np.r_[n, *errors, projected, scale]


def main():
    with Path(__file__).with_name("ties.csv").open(encoding="utf-8") as file:
        data = list(csv.reader(file))[1:]
    print(
        "Print     pairs  affine p50/p90  projective p50/p90  center x/y  scale ratio"
    )
    for label, half in [
        ("regional", (262, 170)),
        ("left", (131.5, 97)),
        ("middle", (122, 97)),
    ]:
        points = np.array([row[1:] for row in data if row[0] == label], float)
        n, m, p, a, b, x, y, scale = compare(points, half)
        print(
            f"{label:9} {n:4.0f}     {m:4.2f}/{p:4.2f}          {a:4.2f}/{b:4.2f}        "
            f"{x:5.1f}/{y:5.1f}   {scale:.3f}"
        )


if __name__ == "__main__":
    main()
