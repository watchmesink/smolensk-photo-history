"""Reproject three undated postwar views using textual landmarks only.

The camera origin is free. Coordinates are local metres, east and north
of 54.7900, 32.0500. Elevations use a separate local datum per photograph.
The last dictionary in each case contains checks excluded from the fit.
"""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import project, fit

sights = {
    # Principal corner, arch, opposite library, street wings
    "clock": (
        364,
        (220, -956, 140, 347, -38),
        dict(
            T=(194, -793, 21),
            H=(195, -794, 13),
            V=(195, -794, 0),
            A=(174, -799, 0),
            W=(137, -803, 13),
            W0=(137, -803, 0),
            L=(218, -788, 15),
            L0=(218, -788, 0),
            N=(234, -734, 15),
            R=(187, -819, 14),
            B=(212, -729, 12),
            E=(227, -668, 12),
        ),
        "T:264,214 H:270,243 V:281,280 A:199,300 W:51,269 W0:67,313 L:360,220 L0:366,264 N:415,107,2 R:220,306,2 B:339,130,2 E:386,61,3",
        dict(
            UnionSW=(83, -776, 30),
            UnionSE=(121, -764, 30),
            UnionNE=(119, -750, 30),
            Union0=(121, -764, 0),
            LateL=(138, -743, 19),
            LateR=(174, -733, 19),
            KozlovaL=(121, -698, 29),
            KozlovaR=(152, -694, 29),
        ),
    ),
    "cathedral": (
        331,
        (392, -635, 218, 341, -24),
        dict(
            G=(238, -145, 30),
            G0=(238, -145, 0),
            H=(288, -131, 61),
            C=(275, -166, 30),
            C0=(275, -166, 0),
            B=(251, -134, 30),
            L=(308, -140, 30),
            SL=(10, 97, -33),
            NR=(-13, 245, -33),
            J=(38, -60, -22),
            k0=(210, -181, 10),
            k3=(202, -267, 9),
            k4=(220, -270, 10),
            k1=(213, -217, 8),
        ),
        "G:234,119 G0:240,166 H:315,57 C:280,132 C0:282,181 B:256,111,2 L:345,114 SL:127,108,1.3 NR:164,75,1.3 J:67,153,1.5 k0:174,177,1.3 k1:164,202,1.3 k3:101,245,1.5 k4:125,251,1.5",
        dict(
            PrimaryW=(115, 308, -20),
            PrimaryE=(168, 312, -20),
            g=(162, -119, -6),
            h=(184, -147, -4),
            Road=(155, -194, -7),
            WA=(192, 399, -20),
            FactoryW=(305, 307, -16),
            FactoryE=(418, 314, -16),
            FactoryBase=(361, 310, -34),
            Mill=(345, 536, -20),
        ),
    ),
    "theater": (
        362,
        (-198, -978, 187, 344, -41),
        dict(
            SW=(-369, -746, 21),
            SE=(-262, -739, 21),
            NE=(-265, -678, 21),
            SW0=(-369, -746, 0),
            SE0=(-262, -739, 0),
            Portico=(-315, -738, 25),
            Left=(-221, -800, 17),
            Right=(-202, -798, 17),
            Foot=(-211, -799, 0),
            Dome=(-214, -758, 23),
            Stage=(-220, -715, 29),
        ),
        "SW:32,122 SE:259,91 NE:305,26 SW0:53,167 SE0:267,136 Portico:143,94 Left:290,236 Right:360,232 Foot:335,274 Dome:366,132,2 Stage:366,55,2",
        dict(
            Lenin=(-305.5, -795, 0),
            Top=(-305.5, -795, 10),
            NewCorner=(-257, -736, 11),
            Gallery=(-254, -732, 9),
        ),
    ),
}


def solve(name, subset=()):
    h, (x, y, z, az, pitch), pts, marks, tests = sights[name]
    spec = dict(
        noise=0.012, xy=200, h0=z, sh=100, pitch=pitch, sp=18, roll=11, f=1.28, dc=0.065
    )
    view = name, 506, h, x, y, az, marks, spec
    res = fit({}, lambda: pts, [view], omit=subset, show=False)
    uv = project(
        np.repeat(res.cameras, len(tests), axis=0), np.array(list(tests.values()))
    )
    camera = res.data[name][0]
    print(f"{name}, omit {','.join(subset) or 'none'}")
    print(
        f"xy {camera[0]:.1f} {camera[1]:.1f}, heading {camera[3]:.1f}, "
        f"RMS {np.mean(np.sum(res.err**2, axis=1))**0.5:.2f} px"
    )
    print(" | ".join(f"{key} {x:.0f},{y:.0f}" for key, (x, y) in zip(tests, uv)))
    return res


if __name__ == "__main__":
    for name in sights:
        solve(name)
    solve("clock", ["W", "W0", "A"])
    solve("theater", ["Dome", "Stage", "Left", "Right", "Foot"])
    solve("cathedral", ["SL", "NR", "J"])
