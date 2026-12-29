"""Testing a view of the linen mill from its south side.
A0445 is marked on 952 x 646 including print edges. Longitudinal roof lines
are modelled as parallel to the preserved western perimeter.
"""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, local, project  # noqa: E402

p = dict(
    ch=(41.7, 2.1),
    cw=(13.25, 1.3),
    th=(10.45, 1.35),
    mh=(35.0, 1.4),
    bh=(15.0, 1.6),
    a=(4.0, 0.78),
    z=(11.0, 3.0),
    rw=(126.0, 21.0),
    bx=(312.0, 11.0),
    by=(378.0, 14.0),
    hz=(70.0, 9.0),
    hx=(900.0, 154.0),
    hy=(2080.0, 310.0),
)


def model(ch, cw, th, mh, bh, a, z, rw, bx, by, hz, hx, hy):
    t = local(396.9, 558.3, a)
    m = {
        "T": t(0.0, 0.0, ch),
        "B": t(0.0, 0.0, bh),
        "M": t(0.0, 0.0, mh),
        "W": (hx, hy, hz),
    }
    for tag, length, ht in [("M", cw, mh), ("T", th, ch), ("B", 19.66, bh)]:
        for i, s in enumerate((-1, 1)):
            m[tag + str(i)] = t(s * length * 0.5, -length * 0.5, ht)
    q = local(bx, by, a)
    m.update(
        L=q(0.0, 0.0, z),
        R=q(rw, 0.0, z),
        F=q(rw * 0.5, 0.0, z),
        N=q(0.0, 100000.0, z),
        E=q(100000.0, 0.0, z),
    )
    return m


alt = [
    (
        "A0445",
        952,
        646,
        334,
        -72,
        9,
        "T:378,179 M:378,192 B:378,228,1.3 M0:365,192 M1:393,192 W:704,113,1.4 L:133,289,3. R:480,283,3. F:311,285,3.",
        dict(
            sx=125.0,
            sy=96.0,
            h0=42.0,
            sh=14.0,
            f=1.18,
            noise=0.0045,
            pitch=-6.0,
            sf=0.33,
            dc=0.085,
        ),
    )
]
view = [
    (
        "P303511",
        620,
        367,
        330,
        83,
        20,
        "T:207,143 M:208,155 B:211,190,1.4 M0:196,156,1.4 M1:220,154,1.4 W:408,126,1.6",
        dict(
            sx=35.0,
            sy=29.0,
            h0=19.0,
            sh=6.0,
            noise=0.0065,
            f=1.44,
            dc=0.1,
            r0=-5.0,
            roll=2.8,
        ),
    )
]


def extra(r, c):
    axes = model(**dict(zip(p, r)))
    N = project(c[:1], np.array([axes["N"]]))[0]
    E = project(c[:1], np.array([axes["E"]]))[0]

    def line(x, y, u, v, s=4.5, Q=N):
        return (
            ((Q[0] - x) * (v - y) - (Q[1] - y) * (u - x))
            / np.hypot((Q[0] - x), (Q[1] - y))
            / s
        )

    return [
        line(172.0, 251.0, 170.0, 288.0),
        line(281.0, 228.0, 321.0, 284.0),
        line(416.0, 241.0, 482.0, 282.0, 7.0),
        line(135.0, 288.0, 478.0, 282.0, 5.0, E),
    ]


def run(v=alt + view, **kw):
    return fit(p, model, v, **dict(dict(extra=extra), **kw))


if __name__ == "__main__":
    r = run(detail=2)
    for tag, opt in [
        (
            "low site",
            dict(v=[(*alt[0][:-1], dict(alt[0][-1], h0=41.0, sh=2.0)), *view]),
        ),
        ("no skyline", dict(omit=["W"])),
        ("no roof ends", dict(omit=["L", "R", "F"])),
        ("no axes", dict(extra=None)),
        ("shorter", dict(changes={"rw": (114.0, 6.0)})),
        ("longer", dict(changes={"rw": (158.0, 5.0)})),
        ("free", dict(omit=["L", "R", "F", "W"])),
    ]:
        q = run(show=False, **opt)
        print(
            tag,
            q.data["A0445"][0][:5].round(2),
            np.round(q.data["A0445"][1:], 2),
            round(q.cost, 2),
        )
