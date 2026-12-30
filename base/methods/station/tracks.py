"""Additional foreground control at the former station. Postulates the same
two telegraph poles and roughly parallel tracks. Test the hypothesis before
using any of the results. Positions in local metres. No photo retrieval.
"""
from geometry import fit, local, project, sensitivity
import numpy as np
import gorodyanka as g

p = dict(
    Xp=(-903, 26.0),
    Yp=(818.0, 23.0),
    Hp=(9.5, 2.1),
    Xl=(-880.0, 43.0),
    Yl=(808.0, 29.0),
    Hl=(12.7, 2.3),
    sl=(0.88, 0.8),
    delta=(0.6, 0.7),
    seth=(1.1, 0.7),
    proj=(1.7, 0.76),
    wire=(0.56, 0.095),
    mx=(-686.0, 95.0),
    my=(747.0, 57.0),
    mh=(17.0, 5.0),
    PLx=(-466.0, 25.0),
    PLy=(662.0, 23.0),
    PLt=(53.0, 9.0),
    PLd=(15.0, 4.0),
    Z=(38.0, 6.0),
)
pp = {**g.p0, **p}


def model(
    Xp,
    Yp,
    Hp,
    Xl,
    Yl,
    Hl,
    sl,
    delta,
    seth,
    proj,
    wire,
    mx,
    my,
    mh,
    PLx,
    PLy,
    PLt,
    PLd,
    Z,
    **kw
):
    q = g.model(**kw)
    q.update(
        Ul=(mx, my, mh),
        T4=(Xp, Yp, Hp + delta - wire * 4.0),
        T=(Xp, Yp, Hp + delta),
        Tb=(Xp, Yp, delta),
        T1=(Xp, Yp, Hp + delta - wire),
        T2=(Xp, Yp, Hp + delta - wire * 2.0),
        T3=(Xp, Yp, Hp + delta - wire * 3.0),
        L=(Xl, Yl, Hl + delta),
        Lb=(Xl, Yl, delta),
        Le=(Xl - sl, Yl - seth, delta),
        E1=(PLx - PLd * 0.665, PLy + PLd * 0.746, PLt),
        E2=(PLx, PLy, PLt),
        E3=(PLx + PLd * 0.665, PLy - PLd * 0.746, PLt),
        E4=(PLx + PLd * 0.665 * 2.0, PLy - PLd * 0.746 * 2.0, PLt - 4.9),
        J=(-788.0, 23.0, Z),
        J0=(-788.0, 23.0, Z - 26.0),
    )
    for prefix, sign in [("N", 1), ("S", -1)]:
        m = local(kw["X"], kw["Y"], kw["a"])
        q[prefix + "Ar"] = m(kw["bx"] + kw["sx"], (kw["st"] + proj) * sign, kw["sta"])
        q[prefix + "Br"] = m(kw["bx"] - 3.0, 0, 11.44)
    return q


v = [
    (
        "P643663",
        246,
        164,
        -941.0,
        850.0,
        136.0,
        "P:135,36 Pm:135,53 V:162,14 Vm:162,38 B:193,9 Bm:193,37 NE:114,70 NE0:114,95 NW:136,68 NL:141,57,1.8 NR:177,54 NBW:189,54 SBW:206,55 SBW0:208,96 NL0:143,95 Sdoor:196,90 NBr:195,72 T:173,17 Tb:179,124 T2:175,29 T4:176,41 Ul:66,76,1.35 L:99,46 Lb:99,107,1.3 Le:107,107,1.3 E1:13,62 E2:18,62 E3:24,66 E4:29,68,1.3",
        dict(noise=0.0075, h0=2.24, sh=0.94, pitch=2.0, roll=2.0, xy=57.0, dc=0.069),
    ),
    (
        "O862794595097",
        229,
        229,
        -930.0,
        833.0,
        135.0,
        "P:69,59 Pm:68,84 V:110,28 Vm:110,64 B:159,21 Bm:159,62 Bb:159,85 NL:77,95 NR:131,88 NE:34,113 NE0:34,152 NW:77,110 NL0:77,153 NBE:143,90 NBW:160,86 SBW:180,91 NBW0:160,152 SBW0:180,152 NSA:135,128 NSB:118,137 NA:125,147 Sdoor:170,145 NBr:171,118 T:186,12,1.3 Tb:196,223,2 T1:188,28,1.4 T2:189,40 T3:190,54 T4:192,67 L:9,76 Lb:7,_,2 Le:22,_,2",
        dict(
            noise=0.009, h0=2.4, sh=1.1, pitch=3.0, roll=2.0, xy=62.0, dc=0.105, f=1.77
        ),
    ),
    (
        "S796076",
        1200,
        785,
        -923.0,
        830.0,
        137.0,
        "P:418,296 Pm:418,374 V:534,208 Vm:534,310 B:668,187 Bm:667,304 Bb:666,366 NL:427,396 NL0:427,560 NR:607,375 NE:315,455,1.8 NE0:315,560,1.8 NW:425,441 NW0:425,560 NBE:616,385 NBW:666,374 SBW:725,386 NBW0:667,570,1.5 NSA:575,520 NSB:540,501,2 NA:559,546 Sdoor:694,536,2 NBr:694,469,1.52 Nv6:440,436 Nv5:465,433 Nv4:490,430 Nv3:514,428 Nv2:539,427 Nv1:564,426,2 Nu5:465,489 Nu6:440,489 NO:415,490 Nw1:356,499,2 T:191,117 T1:192,151 T2:195,185 T3:197,219 T4:199,253 Ul:136,478,1.6 Tb:211,727,1.4 L:42,310 Lb:27,_,2 Le:82,_,2",
        dict(noise=0.006, h0=2.4, sh=1.28, pitch=4.5, xy=62.0, dc=0.054, roll=2.0),
    ),
    (
        "A1392",
        512,
        324,
        -1000,
        854,
        157.0,
        "P:90,149 Pm:90,167 V:105,133 Vm:105,151 B:121,131 Bm:121,154 NBW:125,172 SBW:133,172 NE:79,180 Sdoor:124,200,2 J:290,157 J0:290,179 E1:40,165 E2:47,165",
        dict(
            noise=0.0068, h0=4.0, sh=3.0, pitch=3.0, xy=90.0, dc=0.105, f=0.84, roll=2.0
        ),
    ),
] + [g.vs[k] for k in (0, 1, 2, 5, 6, 8, 9, 10, 11, 12, 18)]
rails = [
    [
        (0, 129, 130, 162),
        (0, 138, 88, 163),
        (0, 114.6, 246, 153.4),
        (0, 119.0, 246, 159.0),
    ],
    [(0, 206.0, 169.0, 226.0), (0, 193.5, 229, 215.4), (0, 199.0, 229, 223.2)],
    [(0, 678.0, 510.0, 771.0), (0, 708.0, 378.0, 781.0)],
]


def vanish(c, az):
    # East-pointing rail direction
    h = np.radians(az)
    return project(
        c[None, :], np.array([[np.sin(h) * 100000.0, np.cos(h) * 100000.0, 0.0]])
    )[0]


def run(*, rot=91.4, coef=1.0, cut=(), town=True, **kw):
    def extr(u, cams):
        out = []
        for k, traces in enumerate(rails):
            if k in cut:
                continue
            c = cams[k]
            V = vanish(c, rot)
            for x, y, a, b in traces:
                # residual on y of line-relation in px
                out.append(
                    ((b - y) - (a - x) * (V[1] - y) / (V[0] - x))
                    / (coef * (max(v[k][1:3]) * 0.007 + 0.072 * abs(b - y)))
                )
        return np.array(out)

    views = v if town else v[:3] + v[4:]
    return fit(pp, model, views, extra=extr, **kw)


if __name__ == "__main__":
    b = run(show=False)
    names = [j[0] for j in v[:3]]
    for k in names:
        print(k, b.data[k])
    print({k: round(b.par[k], 2) for k in p})
    print("A1392", b.data["A1392"])
    test = [
        (
            "no GES and telegraph T",
            dict(omit=["T", "Tb", "T1", "T2", "T3", "T4", "E1", "E2", "E3", "E4"]),
        ),
        ("no light tower", dict(omit=["Ul"])),
        ("omit GES", dict(omit=["E1", "E2", "E3", "E4"])),
        ("no rail", dict(cut=(0, 1, 2))),
        ("no rail 1", dict(cut=(0,))),
        ("no rail 2", dict(cut=(1,))),
        ("no rail 3", dict(cut=(2,))),
        ("no L", dict(omit=["L", "Lb", "Le"])),
        ("no T", dict(omit=["T", "Tb", "T1", "T2", "T3", "T4"])),
        ("no tips", dict(omit=["V", "B", "P"])),
        ("rot 89", dict(rot=89.0)),
        ("rot 94", dict(rot=94.0)),
        ("88 deg", dict(changes=dict(a=(2.0, 0.09)))),
        ("85 deg", dict(changes=dict(a=(5.0, 0.09)))),
        ("89 deg", dict(changes=dict(a=(1.0, 0.09)))),
        ("wide lens", dict(f=0.89)),
        ("long lens", dict(f=1.86)),
        ("loose", dict(level=1.5)),
    ]
    sensitivity(lambda **kw: run(**kw, seed=b.x), test, only=names, base=b)
