"""Former Electrical Technical School. Test the entrance against a plan and three views.

Coordinates relative to 54.7900 N, 32.0500 E, with x east and y north.
Measurements below are numeric observations on available working copies.
"""
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, local  # noqa: E402

# Page 338 of the 2019 edition. Work at 1310 px width on the
# 0.535, 0.707, 0.720, 0.865 crop of the page. North is roughly up.
# Use the centre of the former church and three intersections.
marks = {
    "Herzena": (765 - 424j, 677 - 1591j),
    "Volodarskogo": (725 - 453j, 618 - 1644j),
    "Volodarskogo end": (666 - 351j, 507 - 1520j),
    "Upper St Nicholas": (678 - 318j, 526 - 1504j),
}


def locate(omit=""):
    old, new = zip(*(pair for k, pair in marks.items() if k != omit))
    a, b = sum(old) / len(old), sum(new) / len(new)
    scale = sum((x - a).conjugate() * (y - b) for x, y in zip(old, new)) / sum(
        abs(x - a) ** 2 for x in old
    )

    def conv(point):
        return b + scale * (point - a)

    return (
        conv(704 - 504j),
        max(abs(conv(x) - y) for x, y in zip(old, new)),
        conv(812 - 438j),
    )


# The building was parallel to Zapolnaya. The projection between the wings
# faces northwest. At its front, positive x along the facade is to our left.
door, _, _ = locate()
p = dict(
    x=(round(door.real), 9.0),
    y=(round(door.imag), 9.0),
    angle=(41.9, 2.1),
    w=(17.2, 1.9),
    depth=(11.6, 2.1),
    floor=(4.18, 0.39),
    base=(0.68, 0.22),
    cap=(2.18, 0.35),
    wall=(5.23, 0.65),
    col=(1.87, 0.29),
    pad=(0.49, 0.22),
    step=(2.44, 0.32),
    g=(2.8, 0.33),
)


def model(x, y, angle, w, depth, floor, base, cap, wall, col, pad, step, g):
    f = local(x, y, angle)
    q = {}
    sill = base + floor * 2
    height = base + floor * 3 + 0.68
    for k, u in [
        ("L", w / 2),
        ("R", -w / 2),
        ("M", 0),
        ("U", col),
        ("V", -col),
        ("A", wall),
        ("B", -wall),
    ]:
        for s, z in [
            ("t", height + cap),
            ("h", height),
            ("a", height - 1.42),
            ("b", base + floor - 0.38),
            ("c", sill),
            ("d", base + floor - 1.11),
            ("z", base),
        ]:
            q[k + s] = f(u, pad if s == "h" else 0.0, z)
    for i in [1, -1]:
        q[("L" if i == 1 else "R") + "n"] = f(i * (w / 4 + wall / 2), 0.0, sill + 1.35)
    q["T"] = f(w / 2, -depth / 2, height + cap + 2.10)
    for j in range(3):
        for k, z in [
            ("a", height - 1.3),
            ("b", sill + 0.47),
            ("d", base + floor + 1.01),
            ("z", base + floor - 2.7),
        ]:
            q["S" + str(j) + k] = f(w / 2.0, -step - j * g, z)
    q["F"] = f(w / 2, -depth, height + cap)
    q["Fc"] = f(w / 2, -depth, sill)
    return q


# L/R are corners of the entrance block. A/B are the sides of
# the recess, U/V the inner piers, M the center and S the return wall.
v = [
    (
        "R1197340",
        663,
        457,
        616.0,
        -1640.0,
        175.0,
        (
            "Lt:226,157 Lh:223,181 Lc:225,238 Ln:250,218 Rt:384,175 Rh:385,193 "
            "Rc:385,239 Rz:384,320 Rn:365,225 Aa:271,199 Ba:353,204 Az:271,323 "
            "Bz:352,320 Ua:292,199 Va:329,201 Ub:292,281 Vb:329,281 Uc:292,240 "
            "Vc:329,241 Mz:308,324 Md:308,293 T:175,138 S0a:192,201 S1a:175,203 "
            "S2a:160,205 S0b:192,232 S2b:161,233 S0d:192,269 S1d:176,269 "
            "S2d:161,270 F:128,169,1.3"
        ),
        dict(xy=30.0, pitch=6.0, noise=0.0061, f=1.03),
    ),
    (
        "R1197350",
        464,
        646,
        600.0,
        -1682.0,
        155.0,
        (
            "Lt:2,18 Lh:3,78 Lc:4,201 Ln:68,165 Rn:425,195 Aa:130,123 Ba:378,148 "
            "Az:126,424 Bz:376,418 Ua:196,130 Va:315,142 Uc:196,211 Vc:315,226 "
            "Ub:195,330 Vb:316,332 Uz:192,417 Vz:315,418 Mz:252,422 Md:253,355"
        ),
        dict(xy=32.0, pitch=6.0, noise=0.0071, f=1.51, dc=0.117),
    ),
    (
        "P403376",
        663,
        442,
        597.0,
        -1675.0,
        172.0,
        (
            "Lt:211,43 Lh:208,84 Lc:213,182 Lz:216,352 Ln:258,151 Rt:466,98 "
            "Rh:469,126 Rc:471,202 Rz:482,330 Rn:447,172 Aa:294,125 Ba:422,144 "
            "Az:296,344 Bz:430,335 Ua:320,132 Va:386,141 Ub:330,273 Vb:390,273 "
            "Uc:324,189 Vc:387,194 Mz:373,339 Md:369,290 T:137,35 S0a:160,132 "
            "S2a:111,151 S0b:160,191 S0d:162,262"
        ),
        dict(xy=23.0, pitch=7.0, noise=0.009, dc=0.117, f=1.16),
    ),
]


def evaluate(views=v, **kw):
    return fit(p, model, views, **kw)


if __name__ == "__main__":
    print("Omit map control, entrance (E, N), maximum residual (m), school 27 (E, N)")
    for label in ["", *marks]:
        pos, error, school = locate(label)
        print(
            f"{label or 'none':18} {pos.real:5.0f} {pos.imag:6.0f} {error:5.1f} {school.real:5.0f} {school.imag:6.0f}"
        )
    r = evaluate()
    print("Changes in position (m) and bearings (deg) for the two archive views")
    for label, opts in [
        ("no PastVu", dict(views=v[:2])),
        ("looser dimensions", dict(level=1.6)),
        (
            "no return wall",
            dict(
                omit=["T", "F", "S0a", "S1a", "S2a", "S0b", "S2b", "S0d", "S1d", "S2d"]
            ),
        ),
        ("wider entrance block", dict(changes={"w": (20.5, 0.51)})),
        ("lower floors", dict(changes={"floor": (3.65, 0.11)})),
        ("rotate 4 degrees", dict(changes={"angle": (38.0, 0.4)})),
        ("drop east junction", dict(changes={"x": (602.0, 1.0), "y": (-1710.0, 1.0)})),
    ]:
        t = evaluate(**opts, show=False)
        dist = np.linalg.norm(t.cameras[:2, :2] - r.cameras[:2, :2], axis=1)
        print(
            f"{label:23} {dist[0]:5.1f} {dist[1]:5.1f} {t.cameras[0,3]:5.1f} {t.cameras[1,3]:5.1f}"
        )
