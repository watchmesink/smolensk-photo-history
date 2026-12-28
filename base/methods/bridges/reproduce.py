"""Hypotheses for the 1943 GASO plate. Project an estimated shoreline.
Distances are in metres, x east and y north of 54.79N 32.05E.
Fit is deliberately simple. The current centreline is a proxy for the old bed,
and no assumption that a crossing destroyed by flooding was later repaired is made.
"""
import numpy as np
from scipy.optimize import least_squares
from math import cos, sin, radians
import argparse

# Units are scan pixels on a 339 x 500 reproduction. Left edge, top to bottom.
shore = np.array(
    [
        [135, 155],
        [167, 171],
        [173, 185],
        [192, 198],
        [178, 213],
        [175, 223],
        [176, 249],
        [150, 261],
        [155, 272],
        [100, 288],
        [73, 300],
    ]
)
# Dnieper centreline rounded to metres, local axes as above.
# Derived from https://www.openstreetmap.org/way/173016321
# © OpenStreetMap contributors, ODbL 1.0. https://www.openstreetmap.org/copyright
river = np.array(
    [
        (-2785, 633),
        (-2705, 687),
        (-2635, 735),
        (-2613, 745),
        (-2582, 749),
        (-2539, 747),
        (-2491, 739),
        (-2392, 710),
        (-2350, 693),
        (-2174, 586),
        (-2014, 489),
        (-2009, 486),
        (-1956, 453),
        (-1858, 400),
        (-1784, 361),
        (-1760, 348),
        (-1726, 333),
        (-1686, 320),
        (-1631, 311),
        (-1581, 310),
        (-1552, 313),
        (-1475, 343),
        (-1385, 374),
        (-1311, 395),
        (-1261, 407),
        (-1213, 413),
        (-1159, 409),
        (-1110, 399),
        (-1081, 390),
        (-1050, 375),
        (-1019, 350),
        (-935, 265),
        (-912, 246),
        (-853, 218),
        (-810, 201),
        (-735, 186),
        (-686, 174),
        (-584, 164),
        (-480, 161),
        (-443, 162),
        (-205, 166),
        (-83, 172),
        (64, 179),
        (149, 185),
        (281, 199),
        (336, 208),
        (421, 229),
        (507, 254),
        (597, 279),
        (714, 314),
        (743, 322),
        (773, 335),
        (786, 343),
        (811, 362),
        (865, 417),
        (915, 475),
        (934, 491),
        (959, 508),
        (1030, 538),
        (1052, 545),
        (1137, 572),
        (1209, 593),
        (1293, 627),
        (1352, 659),
        (1436, 714),
        (1741, 954),
        (1839, 1032),
        (1884, 1059),
        (1905, 1070),
        (1922, 1078),
        (1964, 1089),
        (2007, 1099),
        (2095, 1118),
    ],
    dtype=float,
)


def points(b, uv):
    x, y, heading, Z, F, hor, R = b
    a = radians(heading)
    # X increasing to screen right, D forward, Z above water
    tilt = np.arctan((250 - hor) / F)
    u, v = uv.T
    U = (u - 169.5) / F
    V = (v - 250) / F - R * U
    T = Z / np.maximum(0.000001, np.sin(tilt) + V * np.cos(tilt))
    X, D = T * U, T * (np.cos(tilt) - V * np.sin(tilt))
    return np.c_[x + D * sin(a) + X * cos(a), y + D * cos(a) - X * sin(a)]


def line_dist(p, ref):
    t = ref[1:] - ref[:-1]
    d = p[:, None] - ref[:-1]
    a = np.sum(d * t, 2) / np.sum(t * t, 1)
    m = d - np.clip(a, 0, 1)[:, :, None] * t
    r = np.sum(m**2, 2)
    i = np.argmin(r, axis=1)
    c = t[i, 1] * m[range(len(p)), i, 0] - t[i, 0] * m[range(len(p)), i, 1]
    return np.sign(c) * np.sqrt(np.min(r, axis=1))


cases = {
    "DZ_E": ((-874, 234), (-191, 170), 100),
    "DZ_W": ((-874, 234), (-1410, 370), 285),
    "IR_W": ((0, 174), (-188, 166), 276),
    "IR_DZ": ((0, 174), (-874, 234), 276),
    "PY_DZ": ((-191, 166), (-874, 234), 276),
    "PY_E": ((-191, 166), (0, 174), 81),
}


def run(
    mode="DZ_W", radius=53, front=0, shift=0, debug=0, ymin=45, show=True, max_height=95
):
    (X, Y), (fx, fy), head = cases[mode]
    sag = -1 if head > 180 else 1
    uv = np.array(
        [
            [162, 358 + shift],
            [227, 151],
            [153, 151],
            [300, 151],
            [290, 170],
            [162, 136],
            [86, 120],
        ]
    )

    def fun(b):
        _, _, h, Z, F, hor, R = b
        near, far, start, end, rr, d1, d2 = points(b, uv)
        errs = -sag * line_dist(points(b, shore), river)
        # distance to river measured perpendicular to the channel
        reg = [
            (h - head) / 20,
            (Z - 39) / 22,
            (F - 960) / 750,
            (hor - 78) / 34,
            R / 0.035,
        ]
        prox = [
            (near[0] - X) / 23,
            (near[1] - Y - sag * front) / 45,
            (far[0] - fx) / 35,
            (far[1] - fy) / 30,
        ]
        ends = [
            (-sag * line_dist(start[None], river)[0] - radius) / 20,
            (sag * line_dist(end[None], river)[0] - radius) / 20,
            (sag * line_dist(rr[None], river)[0] - radius) / 31,
        ]
        # behind the low structure there must still be water to image left
        tail = (
            np.maximum(0, abs(line_dist(np.array([d1, d2]), river)) - radius * 0.92)
            / 30
        )
        return np.r_[reg, prox, ends, (errs - radius) / 15, tail]

    def trial(H):
        k = radians(H)
        t = np.hypot(X - fx, Y - fy) * 0.37
        init = [X - sin(k) * t, Y - cos(k) * t, H, min(36, max_height - 1), 1100, 78, 0]
        lim = (
            [-3000, -1500, head - 49, 9, 180, ymin, -0.14],
            [3000, 2400, head + 49, max_height, 3200, 110, 0.14],
        )
        return least_squares(fun, init, x_scale="jac", bounds=lim, max_nfev=160)

    r = min((trial(head + i) for i in [0, -23, 23]), key=lambda s: s.cost)
    b = r.x
    if show:
        print(
            "%7s %6.2f" % (mode, r.cost),
            " ".join("%8.1f" % v for v in b[:6]),
            "%8.3f" % b[6],
        )
    if debug:
        print("prior/near/far/bank residuals", r.fun.round(1))
        pts = points(b, np.r_[uv, shore])
        print(
            "water co-ordinates, distance from channel",
            np.c_[np.r_[uv, shore], pts, line_dist(pts, river)].round(0).astype(int),
        )
    return r


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("modes", nargs="*", metavar="SCENARIO", help=", ".join(cases))
    p.add_argument(
        "--half-width",
        type=float,
        default=53,
        help="Approximate half-width of channel, in metres",
    )
    p.add_argument(
        "--max-height",
        type=float,
        default=95,
        help="Maximum height of camera above water, in metres",
    )
    p.add_argument(
        "--shift",
        type=float,
        default=0,
        help="Vertical shift of the near observation, in pixels",
    )
    p.add_argument("--debug", action="store_true")
    opts = p.parse_args()
    if not (opts.max_height > 10 and opts.half_width > 0):
        p.error("Choose max height above 10 m and a positive half-width.")
    print(
        "   case   loss     east    north  bearing   height    focal  horizon    slope"
    )
    for name in opts.modes or list(cases):
        if name not in cases:
            p.error("Unknown scenario: " + name)
        run(
            name,
            radius=opts.half_width,
            shift=opts.shift,
            debug=opts.debug,
            max_height=opts.max_height,
        )
