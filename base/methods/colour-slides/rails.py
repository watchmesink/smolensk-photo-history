"""An internal check on the market slide. Run with only the Python standard library."""
from math import atan, atan2, degrees, radians, tan
from statistics import mean

# Approximate rail centres on the 970 x 685 working copy.
FAR = [(50, 602), (300, 565), (620, 516), (905, 471)]
NEAR = [(300, 631), (620, 574), (905, 517)]


def line(points):
    xm, ym = map(mean, zip(*points))
    a = sum((x - xm) * (y - ym) for x, y in points) / sum(
        (x - xm) ** 2 for x, y in points
    )
    return a, ym - a * xm


def intersection(u, v):
    a, b = line(u)
    c, d = line(v)
    x = (d - b) / (a - c)
    return x, a * x + b


def bearing(dx, dy):
    return degrees(atan2(dx, dy)) % 360


def check(vpx, f, x=280, y=-1640):
    # Approximate track direction on Tenishevoy, toward the city.
    street = bearing(45 - 741, -1325 + 2495)
    heading = street - degrees(atan((vpx - 485.0) / f))

    def angular(px):
        return heading + degrees(atan((px - 485) / f))

    def proj(px, py):
        return 485 + f * tan(radians(bearing(px - x, py - y) - heading))

    print(
        "f",
        f,
        "azimuth",
        round(heading, 1),
        "left and right groups",
        [round(angular(px)) for px in (48, 300, 765, 900)],
        "Gagarina 5 limits",
        [round(proj(*q)) for q in [(-67, -1560), (-23, -1494)]],
        "street near Uritskogo",
        round(proj(-173, -1793)),
    )


if __name__ == "__main__":
    u, v = intersection(FAR, NEAR)
    print("vanishing point", round(u), round(v))
    for f in (815, 1050, 1240, 1480):
        check(u, f)
    for k in (-3, 3):
        xx, yy = intersection(FAR, NEAR[:-1] + [(905, 517 + k)])
        print("last mark shifted", k, "vanishing point", round(xx), round(yy))
        check(xx, 1050)
