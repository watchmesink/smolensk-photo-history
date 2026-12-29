"""Feldsher school. Positions relative to the present central porch.
Do not use the broken flags as rigid point correspondences.
Front edge of the porch at x0. East points into the building.
Left figure is the northern one, at the observer's left when looking east."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, local  # noqa: E402

p = dict(
    x=(-218.3, 1.8),
    y=(-2885.2, 1.4),
    a=(-4.3, 3.8),
    span=(8.9, 1.9),
    height=(2.18, 0.25),
    plinth=(0.20, 0.05),
    step=(0.66, 0.19),
    under=(0.18, 0.08),
    off=(1.03, 0.44),
    rec=(2.7, 0.67),
    ext=(0.37, 0.1),
    dw=(0.73, 0.17),
)


def model(x, y, a, span, height, plinth, step, under, off, rec, ext, dw):
    g = local(x, y, a)
    v = {}
    for tag, k in [("n", 1), ("s", -1)]:
        r = k * span / 2
        v[tag] = g(0, r, step)
        v[tag + "t"] = g(-0.07, r, step + plinth + height)
        v[tag + "b"] = g(-0.08, r, step + plinth)
        v[tag + "e"] = g(-0.42, r, step)
        v[tag + "k"] = g(-0.49, r - k * 0.48, step - under)
        v[tag + "l"] = g(rec - 0.54, r - k * off, step)
        v[tag + "r"] = g(rec - 0.54, r - k * off - k * dw, step)
        v[tag + "c"] = g(-0.15, r + 0.19 * k, step + plinth + height * 0.70)
    v["face"] = g(-0.17, span / 2, step + plinth + height * 0.92)
    v["nR"] = g(0.02, span / 2 - ext, step + plinth + height * 0.51)
    v["sR"] = g(0, -span / 2 - 0.2, step + plinth + height * 0.70)
    return v


vv = [
    (
        "W373718",
        411,
        391,
        -224,
        -2882,
        89,
        "n:239,322 nt:225,43 nb:230,295 nc:199,114 face:220,64 nR:273,171,1.8 nl:278,275,1.5 nr:354,278,2.",
        dict(f=1.38, h0=1.58, sh=0.42, noise=0.014, pitch=5.0, xy=2.3),
    ),
    (
        "D18799346",
        411,
        552,
        -222,
        -2877,
        149,
        "n:99,452 nt:95,106 nb:108,422 nc:84,216 face:105,138 nk:164,491,1.8 s:322,368 st:317,188,2. sb:326,358,1.6 sr:225,376,1.6 sl:235,375,1.4 sk:370,384,1.8",
        dict(f=1.19, h0=1.39, sh=0.48, noise=0.014, pitch=4.0, xy=3.0),
    ),
    (
        "P858863",
        411,
        274,
        -222,
        -2876,
        148,
        "nt:248,0,3. face:253,22 nc:221,87 st:361,127,1.5",
        dict(f=1.42, h0=1.56, sh=0.55, noise=0.019, pitch=10.0, xy=2.9),
    ),
]


def run(**kw):
    return fit(p, model, vv, **kw)


if __name__ == "__main__":
    run(detail=0)
    for keys in [("nk", "sk"), ("nl", "nr", "sl", "sr"), ("nc", "face")]:
        r = run(show=False, omit=keys)
        print(keys, [(i, v[0][0:4].round(1)) for i, v in r.data.items()])
