"""Two additional views of the lower St George's Church. All lengths are in metres."""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, local

# The church runs northeast with the belfry at the southwest end.
# Heights and offsets are assumptions. A common model is fitted across the views.
priors = dict(
    gx=(655.8, 1.0),
    gy=(-309.1, 1.0),
    ang=(45.0, 2.0),
    gh=(26.0, 2.8),
    de=(18.8, 1.9),
    gw=(6.55, 0.65),
    gs=(19.4, 1.0),
    bw=(3.05, 0.34),
    br=(15.0, 1.7),
    bd=(5.0, 1.0),
    bt=(20.0, 2.3),
    ah=(8.6, 1.0),
    gz=(-4.0, 4.0),
    top=(61.0, 1.7),
    small=(52.8, 1.6),
)


def world(gx, gy, ang, gh, de, gw, gs, bw, br, bd, bt, ah, gz, top, small):
    f = local(gx, gy, ang)
    c = local(263.0, -150.0, 37.5)
    q = dict(
        m=f(0, 0, gh),
        m0=f(0, 0, 0.0),
        d=f(0, 0, de),
        a=f(10.5, 0, ah),
        b=f(-gs, 0, br),
        bt=f(-gs, 0, bt),
        bs=f(-gs, 0, br - bd),
        ct=c(31.0, 0.0, top - gz),
        cl=c(19.35, -11.4, small - gz),
        cr=c(42.65, 11.4, small - gz),
    )
    # Three-dimensional corners of the square belfry.
    for k, x, y in [("lf", -1, 1), ("mf", -1, -1), ("rf", 1, -1), ("rr", 1, 1)]:
        q[k] = f(-gs + x * bw, y * bw, br)
        q[k + "s"] = f(-gs + x * bw, y * bw, br - bd)
    # Tangents to an approximately circular eaves line.
    for y in range(8):
        q["d" + str(y)] = f(np.cos(y * np.pi / 4) * gw, np.sin(y * np.pi / 4) * gw, de)
    return q


views = [
    (
        "P361488",
        512,
        341,
        659,
        -370,
        0.0,
        "m:287,8,1.65 d:287,126,1.3 d3:222,130,1.45 d7:353,131,1.45 bt:140,86,1.5 b:142,161,1.35 bs:142,238,1.5 mf:128,162,1.5 lf:105,164,1.5 rf:172,162,1.5 lfs:106,238,1.6 mfs:129,230,1.5 rfs:173,232,1.5 m0:290,302,2",
        dict(noise=0.015, xy=18.0, h0=1.6, sh=2.1, f=1.28, pitch=10.0, dc=0.09),
    ),
    (
        "SBY615697",
        512,
        678,
        630,
        -367,
        20.0,
        "m:264,69 d:267,254,1.7 d2:165,266,1.4 d6:388,270,1.45 bt:154,154 b:156,294,1.25 bs:157,441,1.6 lf:100,295 mf:186,292 rf:225,310,1.5 lfs:100,440,1.5 mfs:187,443,1.4 rfs:225,449,1.4",
        dict(noise=0.014, xy=27.0, f=1.3, h0=1.6, sh=2.3, pitch=12.0, dc=0.105),
    ),
    (
        "P291143",
        298,
        143,
        884,
        -326,
        281.0,
        "m:94,27 m0:94,97,1.7 b:56,60,1.45 d:94,52,1.35 bs:56,80,2 a:122,84 ct:160,43 cl:145,52 cr:172,53",
        dict(noise=0.014, xy=48.0, dc=0.097, pitch=-1.0, h0=3.0, sh=5.5, f=1.9),
    ),
    (
        "SBY324396",
        512,
        219,
        878,
        -333,
        281.0,
        "m:169,58 d:169,100,1.25 m0:169,171,1.7 b:120,121,1.2 bs:120,144,1.7 a:195,145,1.4 ct:301,109,1.45 cl:284,119,1.75 cr:320,119,1.8",
        dict(noise=0.011, xy=57.0, dc=0.17, pitch=-1.0, h0=3.0, sh=5.5, f=1.7, sf=0.47),
    ),
]


def run(**kwargs):
    return fit(priors, world, views, **kwargs)


if __name__ == "__main__":
    r = run()
    for keys in (
        "ct cl cr",
        "cl cr",
        "b bt bs",
        "a",
        "m0",
        "lf mf rf lfs mfs rfs",
        "d d2 d3 d6 d7",
        "m",
    ):
        a = run(omit=keys.split(), show=False)
        print(
            "Omit",
            keys,
            "shifts, m",
            np.round(np.linalg.norm(a.cameras[[1, 3], :2] - r.cameras[[1, 3], :2], axis=1), 1),
        )
    weak = run(level=1.6, show=False)
    print("Widen all priors, x y yaw", weak.cameras[[1, 3]][:, [0, 1, 3]].round(1))
