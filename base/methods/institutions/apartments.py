"""House for officers, Nikolaeva 47. Front and end elevations.
Coordinates digitized from OSM way 100188044. The canopy and telephone lines
are excluded. The short top floor is partly recessed above the main cornice.
"""
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit  # noqa: E402

p = dict(
    x=(0.0, 1.4),
    y=(0.0, 1.4),
    h=(15.4, 1.3),
    b=(4.8, 0.74),
    step=(3.9, 0.56),
    drum=(3.1, 0.7),
)


def model(x, y, h, b, step, drum):
    def g(a, c, z=0):
        return np.array([a + x, c + y, z])

    d = {}
    for k, (i, j) in dict(
        e=(-1163.3, -2027.9),
        q=(-1163.1, -2005.8),
        r=(-1164.9, -2005.8),
        a=(-1164.8, -1993.2),
        c=(-1172.1, -1988.0),
        d=(-1186.3, -1990.4),
        f=(-1204.6, -1995.3),
        n=(-1220.8, -1999.6),
        z=(-1242, -2005.4),
        end=(-1251.5, -2009.4),
        tail=(-1175.9, -2027.8),
    ).items():
        d[k] = g(i, j, h)
        d[k + "m"] = g(i, j, b)
        d[k + "0"] = g(i, j)
        if k in ("r", "a", "c", "d"):
            d[k + "u"] = g(i, j, h + step)
    d["t"] = g(-1172, -1995, h + step + drum)
    d["t0"] = g(-1172, -1995, h + step + drum - 0.9)
    return d


v = [
    (
        "R1199934",
        699,
        485,
        -1105,
        -1952,
        236,
        "e:169,209 em:173,309 q:285,191 qm:285,311 r:301,191,1.3 ru:300,153,1.4 a:407,193 c:476,191 am:407,310 cm:476,310 c0:474,370,1.4 cu:483,148,1.3 d:544,211,1.5 du:537,165,1.5 t:423,96 f:614,238,1.8 fm:615,322,1.8 n:649,250,1.9",
        dict(f=1.17, h0=1.2, sh=1.6, xy=45, pitch=5),
    ),
    (
        "P251090",
        699,
        466,
        -1119,
        -2047,
        296,
        "e:83,122 em:84,251 q:282,139 qm:282,251 r:294,143,1.6 a:406,144 am:406,249 au:402,99,1.8 t:327,55 tail:52,144,1.6 tailm:55,254,1.6",
        dict(f=1.1, h0=0.8, sh=2.0, xy=30, pitch=3),
    ),
]


def run(**kw):
    return fit(p, model, v, **kw)


if __name__ == "__main__":
    r = run(detail=1)
    for keys in [
        ("t", "ru", "cu", "du", "au"),
        ("f", "fm", "n", "d", "du"),
        ("e", "em", "tail", "tailm"),
        ("q", "r", "qm", "ru"),
    ]:
        r = run(show=False, omit=keys)
        print(keys, [v[0][:4].round(1) for v in r.data.values()])
