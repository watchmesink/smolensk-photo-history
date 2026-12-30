"""Compare conflicting source pins. Run with Python 3 and the standard library."""
from math import hypot

# Horizontal coordinates measured on the 746 px version of Commons 17791885.
# Each value gives map x, map y, image column and the uncertainty used for weighting.
SKYLINE = {
    "cathedral belfry": (237, -144, 409, 4),
    "Volkova tower": (274, 99, 362, 5),
    "power station stack": (319, 98, 324, 9),
    "end of visible wall": (124, 85, 466, 13),
    "Ascension": (-25, -594, 580, 6),
    "Ascension belfry": (-53, -593, 595, 6),
    "Resurrection": (-146, -316, 671, 6),
    "Resurrection belfry": (-168, -315, 683, 7),
}


def skyline(x, y, omit=()):
    """Anchor the principal ray to the cathedral, then allow one free scale."""
    east, north = x - 283, y + 134
    terms = {}
    for key, (u, v, column, sigma) in SKYLINE.items():
        if key in omit:
            continue
        a, b = x - u, y - v
        tangent = (north * a - east * b) / (east * a + north * b)
        terms[key] = (tangent, column - 374, sigma)
    f = (sum(t * obs / s**2 for t, obs, s in terms.values()) /
         sum((t / s)**2 for t, _, s in terms.values()))
    residuals = {k: t * f - obs for k, (t, obs, _) in terms.items()}
    rms = (sum(err**2 for err in residuals.values()) / len(residuals))**0.5
    return rms, residuals


def market(x, y, rx=109.6, ry=573.8, height=10.6, width=13.25):
    """First-order size ratio, independent of the assumed focal length."""
    near = hypot(rx - x, ry - y)
    far = hypot(390 - x, 558 - y)
    return (height / near) / (width / far)


if __name__ == "__main__":
    for key, x, y in [("P232648", 356, 1982), ("P343001", 88, 1413)]:
        print(key, "predicted minus measured, in pixels")
        rms, errors = skyline(x, y)
        print({k: round(v, 1) for k, v in errors.items()})
        for drop in ((), ("power station stack", "end of visible wall"),
                     ("Ascension", "Ascension belfry"), ("Resurrection", "Resurrection belfry")):
            print("  RMS", round(skyline(x, y, drop)[0], 1), "omitting", drop)
    print("A1118 observed apparent size ratio", round((126-39)/(422-395), 2))
    for key, x, y in [("P759038", 30, 526), ("P2657654", -309, 491)]:
        scenarios = [market(x, y, 109.6 + dx, 573.8 + dy, h, w)
                     for dx in (-20, 0, 20) for dy in (-15, 0, 15)
                     for h in (9.5, 11.7) for w in (12, 14.5)]
        print(key, "size ratio", round(market(x, y), 2),
              "sensitivity range", round(min(scenarios), 2), round(max(scenarios), 2))
