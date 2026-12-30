"""Link negatives 0-257016-б and 0-257016-а. No image inputs.
Use the full-width reproductions in the civic album for the join.
"""
import csv
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "construction"))
from reprints import errors, solve, project

LEFT, RIGHT = "O875462684440", "O875462680344"
with (HERE / "cinema-ties.csv").open(encoding="utf-8") as file:
    rows = list(csv.DictReader(file))


def pairs(a, b):
    return np.array([[float(r[k]) for k in ("x1", "y1", "x2", "y2")]
                     for r in rows if r["first"] == a and r["second"] == b])


def rays(pixels, yaw, pitch, roll, log_f, x0, y0):
    yaw, pitch, roll = np.radians([yaw, pitch, roll])
    right = np.array([np.cos(yaw), -np.sin(yaw), 0])
    front = np.array([np.sin(yaw), np.cos(yaw), 0])
    up = np.array([0, 0, 1])
    center = front * np.cos(pitch) + up * np.sin(pitch)
    down = front * np.sin(pitch) - up * np.cos(pitch)
    x, y = ((pixels - np.array([x0, y0])) / np.exp(log_f)).T
    dx = x * np.cos(roll) + y * np.sin(roll)
    dy = y * np.cos(roll) - x * np.sin(roll)
    ray = center + dx[:, None] * right + dy[:, None] * down
    return ray / np.linalg.norm(ray, axis=1, keepdims=True)


def plate(q, width=638, height=451):
    yaw, pitch, roll, log_f, x0, y0 = q
    return yaw, pitch, roll, log_f, width / 2 + x0, height / 2 + y0

# Historical front aligned to the current plan of 21 Kommunisticheskaya.
# x across the facade toward the east. y goes toward the rear.
# Two front corners, the rear of the east tower, its lower slit,
# three wall bases and the remote corner. Last column is uncertainty in px.
OBS = np.array([
    [120, 180, 2.8], [139, 170, 2.5], [174, 170, 3.2],
    [156, 236, 4], [138, 267, 6], [224, 274, 5], [341, 274, 6],
    [369, 190, 5], [369, 269, 6],
])


def wall(w, h, tower, length):
    east = np.sin(np.radians(13.25))
    north = np.cos(np.radians(13.25))
    def mark(u, v, z):
        return [458.6 + u*north + v*east, -1107.1 - u*east + v*north, z]
    return np.array([
        mark(-w/2, 0, h), mark(w/2, 0, h), mark(w/2, tower, h),
        mark(w/2, tower/2, h*.35), mark(w/2, 0, 0),
        mark(w/2-1.6, length*.34, 0), mark(w/2-1.6, length*.89, 0),
        mark(w/2-1.6, length, h*.85), mark(w/2-1.6, length, 0),
    ])


def estimate(length=44, focal=735, sites=None, select=slice(None)):
    matches = pairs(LEFT, RIGHT)[select]
    start = np.array([558., -1151., 1.7,
                      246., 3., -3., np.log(focal), 0., 0.,
                      286., 4., 0., np.log(focal), 0., 0.,
                      26., 18.3, 5.84, length])
    sigma = [70, 70, 1.4, 45, 10, 4, .30, 17, 15, 45, 10, 4, .30, 17, 15,
             2, 2., 1.0, 5]
    if sites:
        start[:2], sigma[:2] = sites, [3, 3]

    def error(q):
        left = plate(q[3:9], height=450)
        right = plate(q[9:15])
        overlap = rays(matches[:, :2], *left) - rays(matches[:, 2:], *right)
        observed = rays(OBS[:, :2], *right)
        expected = wall(*q[15:]) - q[:3]
        expected /= np.linalg.norm(expected, axis=1, keepdims=True)
        building = (expected - observed) / OBS[:, 2, None]
        return np.r_[(overlap*700).ravel(), (building * 700).ravel(),
                     (q-start) / sigma, (q[6]-q[12])/.036]

    res = least_squares(error, start, x_scale=sigma, loss="soft_l1", max_nfev=450)
    q = res.x
    print("position %.1f %.1f, yaw %.1f %.1f, shift %.1f, cost %.1f" %
          (q[0], q[1], q[3], q[9], q[9]-q[3], res.cost))
    return q

def local_center(q, a, b, slot, h):
    # The archive published a closer crop. Transfer its center to the
    # wider reproduction before quoting a direction in the catalog.
    data = pairs(a, b)
    ht = next(float(t["height_2"]) for t in rows if t["first"] == a and t["second"] == b)
    map_back = solve(data[:, 2:], data[:, :2], False)
    center = project(map_back, np.array([[319., ht / 2]]))
    d = rays(center, *plate(q[slot:slot + 6], height=h))[0]
    print(b, "center x %.1f, azimuth %.1f" %
          (center[0, 0], np.degrees(np.arctan2(d[0], d[1])) % 360))


if __name__ == "__main__":
    for a, b in dict.fromkeys((t["first"], t["second"]) for t in rows):
        pts = pairs(a, b)
        print(a, b, len(pts), "median / p90 in px",
              "affine", errors(pts, False).round(2),
              "projective", errors(pts, True).round(2))
    print("Joint solution")
    q = estimate()
    local_center(q, LEFT, "R267508", 3, 450)
    local_center(q, RIGHT, "R267504", 9, 451)
    print("Different focal-length priors, then two side lengths and two subsets")
    estimate(focal=550)
    estimate(focal=1020)
    estimate(length=34)
    estimate(length=55)
    estimate(select=slice(0, 12))
    estimate(select=slice(12, None))
