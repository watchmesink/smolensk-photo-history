"""Ground and reverse views of the lower market, incl. a portrait.
Compare local ground model with assumptions about the corner tower in the book reproduction and a distant elevated view. All heights and offsets are estimates.
"""
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, project, local  # noqa: E402


def sensitivity(run, tests, only=(), base=None):
    base = base or run(show=False)
    print(" " * 20, *[k.ljust(8) for k in base.data if not only or k in only])
    for desc, test in tests:
        r = run(show=False, **test)
        print(
            desc[:19].ljust(20),
            *[
                ("%4.1f" % np.linalg.norm(c[:2] - base.data[k][0][:2])).ljust(8)
                for k, (c, sd, err) in r.data.items()
                if not only or k in only
            ],
        )


# The two buildings by the mill garden. Coordinates in local metres.

yard_priors = dict(ha=(13.74, 1.0), hb=(9.85, 0.78), ht=(14.0, 3.2))


def yard(ha, hb, ht):
    q = {}
    for a, x, y, h in [
        ("A", 195.2, 497.5, ha),
        ("B", 197.5, 466.2, ha),
        ("C", 190.2, 538.4, hb),
        ("D", 191.9, 511.6, hb),
        ("E", 300.0, 542.3, ht),
        ("F", 181.5, 496.5, ha),
        ("J", 179.1, 537.7, hb),
    ]:
        q[a] = (x, y, h)
        q[a + "0"] = (x, y, 0.0)
    for n in range(5):
        q["c" + str(n)] = (191.05 + 0.19 * (2 - n), 525.0 + 3.0 * (n - 2), 7.15)
    return q


reverse = [
    (
        "P1201013",
        246,
        164,
        407,
        563,
        258,
        "A:65,92 A0:65,120 B:_,91 B0:_,120 C:159,104 C0:159,122 D:100,102 D0:100,121 E:153,140 c0:116,107 c1:122,107 c2:129,107 c3:135,107 c4:141,108",
        dict(h0=41.0, sh=7.0, sx=5.0, sy=10.0, noise=0.0065, dc=0.21, pitch=-6.0),
    )
]

# The two towers, a gable and a pole. The relative heights of the small tower are uncertain.
p = dict(
    yard_priors,
    cx=(396.9, 1.35),
    cy=(558.3, 1.15),
    ch=(40.5, 2.1),
    cw=(17.5, 1.3),
    b=(0.6, 1.25),
    x=(89.0, 25.0),
    y=(524.0, 9.0),
    h=(9.0, 1.43),
    w=(4.8, 0.85),
    d=(4.4, 1.02),
    a=(2.0, 8.0),
    t=(0.56, 0.058),
    vents=(0.738, 0.035),
    px=(68.0, 21.0),
    py=(525.0, 8.0),
    ph=(9.0, 1.1),
    az=(1.8, 1.5),
    nx=(64.0, 12.0),
    ny=(542.0, 4.0),
    nh=(9.45, 1.33),
)


def model(
    cx, cy, ch, cw, b, x, y, h, w, d, a, t, vents, px, py, ph, az, nx, ny, nh, **kw
):
    q = yard(**kw)
    r = local(cx, cy, az)
    for j, u, v in [
        ("l", -0.5, 0.5),
        ("r", -0.5, -0.5),
        ("k", 0.5, -0.5),
        ("c", -0.5, 0.0),
    ]:
        q["H" + j] = r(cw * u, cw * v, ch)
        q["H" + j + "z"] = r(cw * u, cw * v, b)
    r = local(x, y, a)
    for j, u, v in [
        ("l", -0.5, 0.5),
        ("r", -0.5, -0.5),
        ("k", 0.5, -0.5),
        ("q", 0.5, 0.5),
        ("c", -0.5, 0.0),
        ("e", 0.5, 0.0),
    ]:
        for s, z in [
            ("", h),
            ("u", vents * h),
            ("t", h * 0.934),
            ("m", t * h),
            ("z", 0.0),
        ]:
            q["W" + j + s] = r(d * u, w * v, z)
    q["P"] = px, py, ph
    q["P0"] = px, py, 0.0
    q["N"] = nx, ny, nh
    q["N0"] = nx, ny, 0.0
    return q


vv = [
    (
        *reverse[0][:6],
        reverse[0][6] + " We:148,81 Wez:148,92,1.8",
        dict(reverse[0][7], noise=0.0065),
    ),
    (
        "P301027",
        514,
        323,
        -55,
        529,
        103,
        "Hl:72,114 Hr:89,114 Hc:80,114 Hcz:82,156,2 Wc:164,128 Wcu:164,141 Wcz:164,173,2 F:198,133,2",
        dict(
            h0=2.75, sh=1.6, sx=43.0, sy=13.0, dc=0.092, noise=0.006, f=1.21, pitch=-2.0
        ),
    ),
    (
        "P2695727",
        229,
        229,
        -116,
        519,
        92,
        "Hl:85,76 Hr:98,76 Hcz:91,113,2 Wc:113,98 Wcu:113,102 Wcz:113,114,2 F:159,98,1.4 B:192,97,2",
        dict(
            h0=1.67, sh=0.85, sx=48.0, sy=12.0, dc=0.1, noise=0.009, f=2.21, pitch=-1.0
        ),
    ),
    (
        "S779054",
        1200,
        804,
        -5.0,
        502.0,
        70.0,
        "Hl:869,246 Hr:918,244 Hcz:891,395,2 Wl:563,275 Wr:617,272 Wk:633,275 Wcu:592,310 Wlm:562,344 Wrm:617,342 Wcz:592,413,3 P:524,241 N:319,248 N0:320,420,2 J:747,336 D:974,334,2",
        dict(h0=2.5, sh=1.6, sx=24.0, sy=9.0, dc=0.09, f=1.35, pitch=0.0, noise=0.006),
    ),
    (
        "M468b",
        497,
        715,
        48.0,
        512.0,
        68.0,
        "Wlt:201,24 Wrt:311,14 Wkt:345,30 Wcu:258,74 Wlm:205,134 Wrm:312,124 Wkm:348,136 P:197,22,2",
        dict(
            h0=1.52, sh=0.42, sx=32.0, sy=18.0, dc=0.13, f=1.29, pitch=-4.0, noise=0.009
        ),
    ),
]


def run(v=vv, **kw):
    return fit(p, model, v, **kw)


if __name__ == "__main__":
    r = run(detail=1)
    sensitivity(
        run,
        [
            ("no pole", dict(omit=["P"])),
            ("no gable", dict(omit=["N", "N0"])),
            ("no front", dict(omit=["F", "B", "J", "D"])),
            ("no elevated view", dict(v=vv[1:])),
            ("no P2695727", dict(v=vv[:2] + vv[3:])),
            ("no P301027", dict(v=vv[:1] + vv[2:])),
            ("height", dict(changes={"h": (11.0, 0.4)})),
            ("depth", dict(changes={"d": (6.0, 0.32)})),
            ("angle", dict(changes={"a": (-12.0, 2.0)})),
            (
                "narrow lens",
                dict(v=vv[:-1] + [(*vv[-1][:-1], dict(vv[-1][-1], f=2.3))]),
            ),
            ("relax priors", dict(level=1.4)),
        ],
        base=r,
        only=["S779054", "M468b"],
    )

    for excluded in [("We", "Wez"), ("We", "Wez", "P", "N", "N0", "F", "B", "J", "D")]:
        result = run(omit=excluded, show=False)
        xy = project(
            np.repeat(result.cameras[0:1], 2, 0),
            np.array([result.pts[key] for key in ("We", "Wez")]),
        )
        print("Predict tower top and base in P1201013. Omitted", ", ".join(excluded))
        print("Predicted", xy.round(1).tolist(), "Marked", [[148, 81], [148, 92]])
