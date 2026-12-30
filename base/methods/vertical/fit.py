"""Locate two aerial details using only values in a local grid. No network or image files."""

from math import atan2, degrees

# Each point has a horizontal pixel coordinate, a vertical pixel coordinate,
# then easting and northing in metres relative to 54.79 N, 32.05 E.
# Ground points adapted from OpenStreetMap contributors. See README for the ways.
HILL = {
    "Soboleva junction": (221, 72, 99, 43),
    "northern bend": (155, 205, 45, -75),
    "fork": (293, 353, 155, -194),
    "southern bend": (293, 434, 155, -260),
    "cathedral": (463, 271, 282, -136),
    "belfry": (405, 296, 238, -145),
    "Annunciation church": (310, 207, 161, -82),
}

BLOCK = {
    "Bolshaya and Lenina": (48, 164, 208, -803),
    "Dokuchaeva and Lenina": (227, 135, 352, -778),
    "Rabochiy and Lenina": (381, 99, 483, -751),
    "Bolshaya and Tukhachevskogo": (5, 313, 176, -923),
    "Dokuchaeva and Tukhachevskogo": (168, 356, 304, -956),
    "Rabochiy and Tukhachevskogo": (267, 378, 378, -974),
}


def solve(points):
    """Fit translation, rotation and a single scale. Flip the pixel y-axis first."""
    p = sum(complex(u, -v) for u, v, x, y in points) / len(points)
    q = sum(complex(x, y) for u, v, x, y in points) / len(points)
    factor = sum((complex(x, y) - q) * (complex(u, -v) - p).conjugate()
                 for u, v, x, y in points) / sum(
        abs(complex(u, -v) - p) ** 2 for u, v, x, y in points
    )

    def project(u, v):
        return q + factor * (complex(u, -v) - p)

    return project, factor


def check(label, controls, targets):
    points = list(controls.values())
    project, k = solve(points)
    print(f"{label}   {abs(k):.4f} m/px   {degrees(atan2(k.imag, k.real)):+.1f} degrees")
    print("Control                             fit (m)   held out (m)")
    errors = []
    for i, (name, (u, v, x, y)) in enumerate(controls.items()):
        held_out, _ = solve(points[:i] + points[i + 1:])
        error = abs(project(u, v) - complex(x, y))
        errors.append(abs(held_out(u, v) - complex(x, y)))
        print(f"{name:35} {error:7.1f} {errors[-1]:13.1f}")
    for name, pos in targets.items():
        z = project(*pos)
        lat = 54.79 + z.imag / 111319.6577
        lon = 32.05 + z.real / 64327.92596
        print(f"{name:25}  {z.real:.0f} E  {z.imag:.0f} N   {lat:.6f}  {lon:.6f}")
    return max(errors)


if __name__ == "__main__":
    hill = check("O5392243656714", HILL, {"arrow tip": (315, 429)})
    block = check("O915805549578", BLOCK, {
        "rectangle": (241, 147), "upper oval": (259, 168), "lower oval": (244, 234)
    })
    if round(hill, 1) != 19.2 or round(block, 1) != 10.3:
        raise SystemExit("Check the point table and update the documented results.")
