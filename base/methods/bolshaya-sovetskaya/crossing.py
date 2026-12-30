"""A horizontal fit for five successive archive photographs. Standard library only.

Coordinates are local east and north in metres at 54.7900 N, 32.0500 E.
The same camera station is an approximation. Heading is free for each shot.
"""
from itertools import product
from math import atan, atan2, degrees, tan, tau

ORIGIN = complex(218.13, -787.61)  # library, start of the straight wall
EDGE = complex(0.242, 0.970)  # unit direction along that wall, towards the river
DOOR = complex(212.4, -815.0)  # across Lenina, on the cut corner

# Horizontal coordinates measured on 490 px wide copies near sill level.
# Near corner, three window centers in order away from it, then the arch.
# Windows at the edge use their visible jamb to estimate the center.
FRAMES = {
    2916: (55, 2, None, None, 213),
    2917: (441, 382, 245, 0, None),
    2918: (None, 469, 332, 70, None),
    2919: (433, 371, 235, -14, None),
    2920: (157, 101, None, None, 311),
}


def solve(first=2.28, spacing=3.72, door=DOOR, focus=1090, skip=None, height=3.85):
    points = [ORIGIN + x * EDGE for x in (0, first, first + spacing, first + 2 * spacing)]
    points.append(door)

    def test(distance, offset, focal):
        pos = ORIGIN + EDGE * complex(distance, offset)
        rays = [atan2((p - pos).real, (p - pos).imag) % tau for p in points]
        cost = ((focal - focus) / 240) ** 2 + ((offset - 3.6) / 0.85) ** 2
        cost += ((distance - 15) / 9) ** 2
        if skip != 4 and height:
            cost += ((height * focal / abs(door - pos) - 125) / 20) ** 2
        fits = []
        for number, row in FRAMES.items():
            kept = [j for j, x in enumerate(row) if x is not None and j != skip]
            # Each mark gives an estimate of the optical axis.
            center = sum(rays[j] - atan((row[j] - 245) / focal) for j in kept) / len(kept)
            screen = [245 + focal * tan(ray - center) for ray in rays]
            cost += sum(((screen[j] - row[j]) / (13 if j in (3, 4) else 7)) ** 2
                        for j in kept)
            fits.append((number, degrees(center), screen))
        return cost, pos, fits

    # Refine the best grid point. A small search region is appropriate
    # because the facade, its side of the street and the facing are assumed.
    center = (15, 3.6, 1170)
    for step, span in ((1.0, 7), (0.25, 5), (0.0625, 5), (0.015625, 5)):
        grid = [[p + i * unit * step for i in range(-span, span + 1)]
                for p, unit in zip(center, (1, 0.4, 110))]
        center = min((v for v in product(*grid) if v[0] > first + 2 * spacing + 0.15
                      and v[1] > 0 and v[2] > 350), key=lambda v: test(*v)[0])
    # The focal length trades off against the offset. Search that
    # diagonal as well as the three coordinate directions.
    for step in (60, 30, 15, 7.5, 3.75, 1.875):
        for _ in range(10):
            d, b, f = center
            candidates = [(d + u * step / 200, b * f / (f + t * step) + v * step / 900, f + t * step)
                          for u, v, t in product(range(-1, 2), repeat=3) if f + t * step > 350]
            nxt = min(candidates, key=lambda a: test(*a)[0])
            if nxt == center:
                break
            center = nxt
    _, pos, fits = test(*center)
    return pos, center[2], fits


def main():
    print("case                      east   north  f(px)   bearings 2916 to 2920  | arch x in 2916, 2920")
    for title, opts in (
        ("all", {}),
        ("no arch", {"skip": 4}),
        ("no edge window", {"skip": 3}),
        ("no door height", {"height": 0}),
        ("shorter bays", {"first": 1.96, "spacing": 3.4}),
        ("longer bays", {"first": 2.7, "spacing": 4.0}),
        ("door shifted east 1 m", {"door": DOOR + 1}),
        ("door shifted west 1 m", {"door": DOOR - 1}),
        ("shorter focus", {"focus": 750}),
        ("longer focus", {"focus": 1350}),
    ):
        pos, focal, fits = solve(**opts)
        headings = " ".join(f"{h:4.0f}" for _, h, _ in fits)
        print(f"{title:23} {pos.real:6.1f} {pos.imag:7.1f} {focal:5.0f} {headings}  | "
              f"{fits[0][2][4]:.0f} {fits[-1][2][4]:.0f}")


if __name__ == "__main__":
    main()
