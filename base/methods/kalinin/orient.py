"""An approximate common station for the Kalinin plant views, Smolensk.

Positions are local east, north in metres. Only the October view sets the
camera station. Transfer of directions assumes a single approximate station
for all three exposures. No images or network accesses are involved.
"""
from pathlib import Path
import sys
import csv
import numpy as np
from compare import compare

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, local, rays  # noqa: E402

# D and B refer to the church of St Michael and its bell tower, T to the
# stack. R and C are the far and near ruins. Extents are working estimates.
p = dict(
    tx=(-1807.0, 7.0),
    ty=(1030.0, 13.0),
    tz=(29.0, 5.0),
    tw=(1.34, 0.27),
    hz=(20.0, 6.0),
    hh=(35.4, 1.96),
    h0=(19.4, 1.55),
    hc=(24.0, 2.15),
    X=(-1840.0, 19.0),
    Y=(995.0, 19.0),
    W=(20.0, 6.0),
    L=(29.0, 10.0),
    A=(10.5, 4.6),
    Z=(20.0, 4.0),
    Zr=(6.3, 1.71),
    Zb=(2.4, 0.51),
    Xf=(-1798.0, 14.0),
    Yf=(1080.0, 14.0),
    Za=(4.0, 1.5),
    AA=(9.0, 10.0),
    FW=(25.0, 7.0),
    FL=(29.0, 6.0),
    ZH=(5.4, 0.97),
)


def model(
    tx, ty, tz, tw, hz, hh, h0, hc, X, Y, W, L, A, Z, Zr, Zb, Xf, Yf, Za, AA, FW, FL, ZH
):
    q = dict(
        D=(-1994.6, 64.22, hz + hh),
        J=(-1994.6, 64.22, hz + hh + 3.1),
        B=(-1953.0, 84.6, hz + hc),
        B0=(-1953.0, 84.6, hz),
        D0=(-1994.6, 64.22, hz),
        G=(-1994.6, 64.22, hz + h0),
        DR=(-2006.0, 62.7, hz + h0 - 5.0),
        DL=(-1983.0, 66.0, hz + h0 - 4.0),
    )
    for k, x in [("T", 0.0), ("Ta", tw), ("Tb", -tw)]:
        q[k] = (tx + x, ty, tz)
    g = local(X, Y, A)
    for k, x, y in [("R", 0.0, 0.0), ("Rl", 0.0, -L), ("Rr", -W, 0.0)]:
        q[k] = g(x, y, Z)
    for k, z in [("U", Z + Zr), ("V", Z + Zb)]:
        q[k] = g(-1.28, -2.3, z)
    f = local(Xf, Yf, AA)
    for k, x, y in [("C", 0.0, 0.0), ("Cl", 0.0, -FL), ("Cr", -FW, 0.0)]:
        q[k] = f(x, y, Za + ZH)
        q[k + "0"] = f(x, y, Za)
    return q


v = [
    (
        "R298628",
        600,
        384,
        -1751,
        1163,
        199.0,
        "D:205,66 J:205,63 G:205,76 B:177,78 D0:205,95 DR:218,83 DL:193,82 T:363,85 Ta:356,84 Tb:372,85 R:468,105 Rl:393,108 Rr:548,118 U:463,71 V:462,95 C:383,266 Cl:198,220 Cr:591,247 C0:383,332,1.8 Cl0:199,294,2.8 Cr0:591,330,4.",
        dict(h0=28.0, sh=8.0, pitch=-7.0, xy=58.0, f=1.38, noise=0.006),
    )
]


def run(**kw):
    return fit(p, model, v, **kw)


def directions(camera, prints):
    u, y = np.asarray(prints).T
    v = rays(np.tile(camera, (len(u), 1)), u, y)
    return np.degrees(np.arctan2(v[:, 0], v[:, 1])) % 360


def main():
    with Path(__file__).with_name("ties.csv").open(encoding="utf8") as file:
        rows = list(csv.reader(file))[1:]
    centers = [(299.5, 191.5)]
    for name, m in [("left", (131.5, 97.0)), ("middle", (122.0, 97.0))]:
        t = np.array([v[1:] for v in rows if v[0] == name], float)
        centers.append(compare(t, m)[-3:-1])
    base = run(show=False)
    print(
        " October, left and middle bearings in degrees. Shift from first row in metres."
    )
    tests = [
        ("Base", {}),
        ("Omit stack", dict(omit="T Ta Tb".split())),
        ("Omit far roof", dict(omit="R Rl Rr U V".split())),
        ("Omit near roof", dict(omit="C C0 Cl Cl0 Cr Cr0".split())),
        ("Move stack west", dict(changes=dict(tx=(-1833.0, 6.0)))),
        ("Move stack east", dict(changes=dict(tx=(-1781.0, 6.0)))),
        ("Change near angle", dict(changes=dict(AA=(-38.0, 3.0)))),
        ("Looser constraints", dict(level=1.65)),
    ]
    print("Scenario              E       N       Oct   left middle  shift  cost")
    for name, options in tests:
        trial = run(**options, show=False)
        camera = trial.cameras[0]
        shift = np.linalg.norm(camera[:2] - base.cameras[0, :2])
        print(
            f"{name:20}",
            " ".join(
                f"{z:7.1f}"
                for z in [*camera[:2], *directions(camera, centers), shift, trial.cost]
            ),
        )


if __name__ == "__main__":
    main()
