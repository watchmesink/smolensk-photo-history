"""Two photographs of Svirskaya church. A test of visibility, not a survey.

Run with Python 3 and the standard library. Pixel measurements, a few points
on a historical map and rough building dimensions suffice. No file I/O.
"""

from cmath import phase
from math import degrees, radians, sin, cos

# The real part is east, the imaginary part is north. The origin of the
# metric frame is 54.790000 N, 32.050000 E. The map has y increasing down.
CHURCH = complex(-1994.6, 64.2)
BELL = complex(-1953.0, 84.6)
PLAN = complex(617, -427)
POINTS = (
    (PLAN, CHURCH),
    (complex(454, -415), complex(-2301, 29)),
    (complex(416, -289), complex(-2373, 208)),
)
# The photograph looks down an open yard. Test two short parallel buildings
# and a more distant gable, without assigning present-day addresses to them.
HOUSES = (complex(427, -487), complex(369, -515), complex(339, -527))

# All x observations are on images scaled to 703 px wide. The right edge
# of the first frame hides the nearest block behind a large chimney.
# Each tuple gives the position of the axis of the church, the apparent
# width under its roof, the offset of the oculus and the x offsets of
# the gable and approximate roof centers relative to the church.
OBS = {
    "A1109": (433, 46, -5, (17, 119, None)),
    "A1455": (197, 48, -5, (28, 143, 266)),
}


def registration(pairs):
    """Least squares similarity from map pixels to east and north."""
    src = sum(p for p, q in pairs) / len(pairs)
    dst = sum(q for p, q in pairs) / len(pairs)
    scale = sum((p - src).conjugate() * (q - dst) for p, q in pairs)
    scale /= sum(abs(p - src) ** 2 for p, q in pairs)
    return lambda p: dst + scale * (p - src)


def offset(camera, target, center, focal):
    """Signed horizontal displacement from the church, positive right."""
    z = (target - camera) / (CHURCH - camera)
    q = -z.imag / z.real
    return q * (focal + center * center / focal) / (1.0 - q * center / focal)


def evaluate(camera, observation, houses, side="west", use_houses=True):
    center, width, opening, places = observation
    center -= 351.5
    scale = 2.20
    focal = abs(CHURCH - camera) * scale
    ray = degrees(phase(CHURCH - camera))
    azimuth = 90 - ray - degrees(phase(complex(focal, center)))
    azimuth %= 360
    axis = complex(cos(radians(7.5)), sin(radians(7.5)))
    if side == "south":
        axis *= 1j
    corners = [CHURCH + axis * complex(x, y)
               for x in (-8.5, 8.8) for y in (-8.3, 8.3)]
    def dx(p):
        return offset(camera, p, center, focal)

    bounds = [dx(p) for p in corners]
    projected = max(bounds) - min(bounds)
    eye = dx(CHURCH - 8.5 * axis)
    predicted = [dx(p) for p in houses]
    screen = dx(BELL)
    score = ((projected - width) / 6) ** 2 + ((opening - eye) / 2.4) ** 2
    if use_houses:
        for location, estimate, spread in zip(places, predicted, (54, 80, 110)):
            if location is not None:
                score += ((location - estimate) / spread) ** 2
    # Bell tower position is withheld from the fit.
    return score, (azimuth, projected, eye, screen, min(bounds), max(bounds), *predicted)


def search(name, controls=POINTS, use_houses=True, alternate=False, yard=True):
    apply = registration(controls)
    houses = [apply(h) for h in HOUSES]
    best = None
    # The yard option favors a spot near the row of blocks, as both
    # photos look down across roofs. It does not identify a building.
    # Sample the western group of buildings across the open yard. A choice
    # elsewhere in the area is possible with a different assumed lens.
    for u in range(196, 320):
        for v in range(492, 590):
            camera = apply(complex(u, -v))
            if alternate:
                camera = CHURCH + 1j * (camera - CHURCH)
            score, stats = evaluate(camera, OBS[name], houses,
                                    "south" if alternate else "west",
                                    use_houses and not alternate)
            if yard:
                score += ((u - 264) / 22) ** 2 + ((v - 540) / 24) ** 2
            if best is None or score < best[0]:
                best = (score, camera, stats, u, v)
    return best


def main():
    reg = registration(POINTS)
    print("Map residuals in meters", [round(abs(reg(p)-q)) for p, q in POINTS])
    for name in OBS:
        print(name)
        for label, kwargs in [
            ("west", {}),
            ("two controls", {"controls": POINTS[:2]}),
            ("wider area", {"yard": False}),
            ("omit houses", {"use_houses": False}),
            ("south", {"alternate": True}),
        ]:
            _, camera, stats, u, v = search(name, **kwargs)
            angle, width, eye, bell, left, right, *projections = stats
            print(f"{label:14} map {u}, {v}   camera {camera.real:.0f}, {camera.imag:.0f}"
                  f"   bearing {angle:.0f}   width {width:.1f}   opening {eye:.1f}"
                  f"   belfry {bell:.1f}   church [{left:.1f}, {right:.1f}]"
                  f"   roofs {list(map(round, projections)) if label != 'south' else '-'}")


if __name__ == "__main__":
    main()
