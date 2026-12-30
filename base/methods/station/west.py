"""Views from the western approach to Smolensk station in 1941.
Use only named points and numbers. Local metres east and north from 54.79 N, 32.05 E.
"""
import numpy as np
from geometry import fit, local, project

priors = dict(
    x=(-1885.0, 94.0),
    y=(853.0, 16.0),
    angle=(1.0, 5.0),
    length=(16.0, 4.0),
    width=(8.0, 2.0),
    height=(8.5, 1.8),
    cathedral=(64.0, 15.0),
    grade=(23.0, 9.0),
    street=(0.0, 12.0),
)


def layout(x, y, angle, length, width, height, cathedral, grade, street):
    # The long wall with three openings is assumed to face the highway.
    post = local(x, y, angle)
    pts = dict(
        C=(282.0, -136.0, cathedral),
        L=(-1839.0, 1153.0, grade),
        R=(-1806.0, 1146.0, grade),
        J=(-1727.0 + street, 903.0, 0.0),
        K=(-1756.0 + street, 1137.0, grade),
    )
    for k, i, j in [("NE", 1, 1), ("NW", -1, 1), ("SE", 1, -1), ("SW", -1, -1)]:
        pts[k] = post(i * length / 2, j * width / 2, height)
        pts[k + "0"] = post(i * length / 2, j * width / 2, 0.0)
    return pts


views = [
    (
        "P512302",
        492,
        328,
        -1840.0,
        300.0,
        0.0,
        "L:249,99,1.45 R:317,99,1.55 J:479,240,2.4 K:411,99,2.3 SW:62,242,1.5 SE:116,242,1.5 NE:125,236,1.8 SW0:61,280,1.4 SE0:115,281,1.4",
        dict(sx=219.0, sy=338.0, h0=74.0, sh=33.0, f=2.1, sf=0.71, pitch=-6.0),
    ),
    (
        "A1438",
        571,
        377,
        -2040.0,
        904.0,
        123.0,
        "NE:72,157 NW:91,154 SW:118,156 NE0:72,191,1.5 NW0:91,192,1.3 SW0:118,192,1.5 C:219,148,1.5",
        dict(h0=5.0, sh=3.0, f=1.12, sy=13.0, sx=160.0, pitch=-2.0),
    ),
    (
        "A1440",
        503,
        318,
        -2016.0,
        904.0,
        106.0,
        "NE:215,129 NW:245,128 SW:284,130 NE0:215,178,1.8 NW0:245,182,1.5 SW0:284,182,1.4 C:316,140,1.5",
        dict(h0=2.3, sh=2.1, f=1.24, sy=13.0, sx=160.0, pitch=0.0),
    ),
]


def solve(cases=views, **opt):
    return fit(priors, layout, cases, noise=0.0065, **opt)


# Segments on receding rail edges, unused in the camera fit. Positions rounded
# to pixels. A1440 supplies just one clear segment, with wagons on the right.
segments = {
    "A1438": [
        (357, 231, 523, 255),
        (306, 227, 470, 252),
        (202, 209, 351, 230),
        (373, 250, 521, 275),
        (402, 270, 524, 296),
        (373, 257, 492, 283),
        (257, 229, 368, 249),
        (404, 278, 509, 301),
    ],
    "A1440": [(247, 191, 338, 200)],
}


def rail_error(cam, lines, angle=0):
    # Compare predicted and measured angles at the centre of each segment.
    phi = np.radians(angle)
    far = cam[:3] + 1e6 * np.array([np.cos(phi), np.sin(phi), 0.0])
    x, y = project(cam[None, :], far[None, :])[0]
    x1, y1, x2, y2 = np.array(lines).T
    predicted = np.arctan2((y2 + y1) / 2 - y, (x1 + x2) / 2 - x)
    observed = np.arctan2(y2 - y1, x2 - x1)
    return np.median(np.abs((np.degrees(predicted - observed) + 90) % 180 - 90))


def report():
    trials = [
        ("baseline", {}),
        (
            "smaller building",
            dict(changes=dict(length=(11.0, 1.0), width=(6.0, 1.0), height=(6.0, 1.0))),
        ),
        (
            "larger building",
            dict(
                changes=dict(length=(21.0, 1.0), width=(10.0, 1.0), height=(12.0, 1.0))
            ),
        ),
        ("no cathedral", dict(omit=["C"])),
        ("no road bends", dict(omit=["J", "K"])),
        ("no reverse view", dict(cases=views[1:])),
        (
            "weak position",
            dict(
                cases=[
                    (*v[:3], -2150.0, *v[4:-1], dict(v[-1], sx=325.0)) if i else v
                    for i, v in enumerate(views)
                ]
            ),
        ),
    ]
    baseline = None
    for name, options in trials:
        result = solve(**options, show=False)
        if baseline is None:
            baseline = result
        print(name, "building centre", *np.round(result.x[:2], 1))
        for tag in segments:
            cam = result.data[tag][0]
            displacement = np.linalg.norm(cam[:2] - baseline.data[tag][0][:2])
            print(
                f"  {tag} at {cam[0]:.0f}, {cam[1]:.0f}   bearing {cam[3]:.1f}°   change {displacement:.1f} m"
            )
    print("Rail check, median absolute angle error in degrees")
    for tag, cam in zip(segments, baseline.cameras[-2:]):
        print(
            tag,
            {a: round(float(rail_error(cam, segments[tag], a)), 2) for a in (-2, 0, 2)},
        )


if __name__ == "__main__":
    report()
