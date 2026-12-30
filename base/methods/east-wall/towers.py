"""Two tower identifications. Run with NumPy and SciPy, offline."""


import numpy as np
from scipy.optimize import least_squares


def east(a):
    return np.array([np.sin(np.radians(a)), np.cos(np.radians(a))])


# The first two points mark the edges of the silhouette, followed by the
# opening below the central pair. Then come five pairs of slots.
# Geometry of southern facets by w99413191. Face toward the wall at 192°.
observations = [
    (
        "A0269",
        380,
        [72, 345, 243, 108, 132, 169, 194, 233, 256, 289, 307, 328, 339],
        204.0,
        34.0,
    ),
    (
        "P421570",
        380,
        [130, 333, 229, 149, 159, 178, 193, 218, 234, 259, 275, 296, 307],
        188.0,
        46.0,
    ),
]


def points(r, face, w):
    center = np.array([970.0, -16.5])
    q = []
    for i in range(-2, 3):
        a = face - i * 22.5
        c = center + r * np.cos(np.radians(11.25)) * east(a)
        if i == 0:
            hole = c
        t = r * np.sin(np.radians(11.25)) * east(a - 90.0)
        q.extend([c - w * t, c + w * t])
    profile = np.array([center + r * east(face + (j + 0.5) * 22.5) for j in range(16)])
    return np.array([hole] + q), profile


def residual(v, N, omit, stats=False):
    r, face, w = v[:3]
    q, u = points(r, face, w)
    e = [(r - 9.75) / 0.52, (face - N) / 2.0, (w - 0.36) / 0.065]
    for j, (k, width, obs, az, d) in enumerate(observations):
        a, l, delta, scale = v[3 + 4 * j : 7 + 4 * j]
        eye = np.array([970.0, -16.5]) + l * east(a)
        yaw = a - 180 + delta
        f = scale * width

        def proj(p):
            return width * 0.5 + f * ((p - eye) @ east(yaw + 90)) / (
                (p - eye) @ east(yaw)
            )

        silhouette = proj(u)
        p = np.r_[silhouette.min(), silhouette.max(), proj(q)]
        ures = p - obs
        e.extend((ures / np.r_[5.0, 5.0, 4.0, [3.0] * 10])[~np.isin(range(13), omit)])
        e.extend([(a - az) / 12.0, (l - d) / 17.0, delta / 10.0, (scale - 1.36) / 0.46])
        if stats:
            print(k, "residuals (pixels)", np.round(ures, 1))
    return e


def solve(N=192.0, omit=(), stats=False):
    s = [9.75, N, 0.36, 204.0, 34.0, -2.0, 1.4, 188.0, 46.0, -7.0, 1.15]
    r = least_squares(residual, s, args=(N, omit), loss="soft_l1")
    if stats:
        residual(r.x, N, omit, True)
    print(f"Normal {N:.1f}° omit {omit} cost {r.cost:.2f}", end=" ")
    for a, l, delta, f in np.reshape(r.x[3:], (2, 4)):
        print(
            (np.array([970.0, -16.5]) + l * east(a)).round(1),
            f"{a-180+delta:.1f}°",
            end=" ",
        )
    print()
    return r


# Width, height, left pair x positions, next pair x positions, top and
# bottom y of one slot in that pair, (x, y) of the small slit and the
# opening under the pointed hood. Coordinates from each print's top left.
marks = {
    "P1434093": (465, 310, 167, 186, 219, 242, 105, 145, (153, 199), (229, 189)),
    "G044a": (418, 496, 66, 94, 142, 174, 79, 132, (45, 212), (157, 204)),
    "P421570": (465, 310, 220, 236, 268, 287, 90, 128, (244, 137), (280, 168)),
    "A0269": (465, 468, 208, 238, 285, 315, 132, 191, (242, 199), (297, 255)),
    "P906532": (465, 310, 43, 81, 143, 179, 84, 155, (19, 251), (161, 244)),
    "P1298291": (465, 310, 49, 86, 145, 180, 60, 130, (26, 223), (165, 214)),
}


def measure():
    print(
        "Print  horizontal  vertical  horizontal range for ±3 px  vertical range for ±3 px"
    )
    for tag, (_, _, a, b, c, d, top, bot, (x, y), (X, Y)) in marks.items():
        step = (c + d - a - b) / 2
        high = bot - top

        def spread(v, w):
            return [
                round(
                    float(f(vv / ww for vv in (v - 6, v + 6) for ww in (w - 6, w + 6))),
                    2,
                )
                for f in (min, max)
            ]

        print(
            tag,
            round((X - x) / step, 2),
            round((y - Y) / high, 2),
            spread(X - x, step),
            spread(y - Y, high),
        )


if __name__ == "__main__":
    measure()
    print("East, north, bearing for A0269 and P421570")
    solve(stats=True)
    for omit in [(2,), (3, 4, 11, 12), (0, 1), (9, 10, 11, 12), (3, 4, 5, 6)]:
        solve(omit=omit)
    for face in [169.5, 197.0, 214.5]:
        solve(face)
