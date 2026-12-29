"""Plot three arrow tips on the 1941–1943 city map relative to Blonye Garden.
See README.md for page, plot coordinates and the independent street comparisons.
No image data or third-party packages are required.
"""
from math import hypot

# Map u to the right, v down. Local metres east and north from 54.79 N, 32.05 E.
# Straight sides extrapolated over the small cut corners on the modern outline.
CORNERS = {
    "NW": (215, 453, -373, -862),
    "NE": (736, 559, -134, -857),
    "SE": (653, 934, -129, -1038),
    "SW": (148, 830, -370, -1042),
}
TIPS = {10: (827, 729), 11: (593, 466), 12: (710, 482)}


def fit(corners):
    source = [complex(u, -v) for u, v, _, _ in corners]
    target = [complex(x, y) for _, _, x, y in corners]
    p0, q0 = sum(source) / len(source), sum(target) / len(target)
    scale = sum((p - p0).conjugate() * (q - q0) for p, q in zip(source, target))
    scale /= sum(abs(p - p0) ** 2 for p in source)

    def transfer(u, v):
        point = q0 + scale * (complex(u, -v) - p0)
        return point.real, point.imag

    return transfer


def run():
    full = fit(list(CORNERS.values()))
    models = {}
    for corner, (u, v, x, y) in CORNERS.items():
        trial = fit([p for name, p in CORNERS.items() if name != corner])
        models[corner] = trial
        a, b = trial(u, v)
        print(f"Held out {corner}: error at that corner {hypot(a-x, b-y):.1f} m")
    for number, (u, v) in TIPS.items():
        x, y = full(u, v)
        moves = []
        for model in models.values():
            a, b = model(u, v)
            moves.append(hypot(a-x, b-y))
        lat = 54.79 + y / 111319.6577
        lon = 32.05 + x / 64327.92596
        print(f"Marker {number}: ({x:.1f}, {y:.1f}) -> {lat:.5f} N {lon:.5f} E, "
              f"max shift {max(moves):.1f} m")


if __name__ == "__main__":
    run()
