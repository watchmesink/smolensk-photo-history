"""University dormitory, trial fit of the courtyard of 7/2 2nd Krasninskaya.
A window spacing alone cannot show whether another site used the same design."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, local  # noqa: E402

p = dict(
    x=(-538.6, 1.4),
    y=(-1966.4, 1.4),
    a=(0.0, 1.4),
    w=(13.6, 0.6),
    length=(52.5, 2.0),
    f=(47.5, 2.0),
    dep=(14.0, 1.2),
    h=(15.4, 1.2),
    rail=(0.98, 0.46),
    rise=(0.6, 1.0),
    q=(0.54, 0.20),
)


def model(x, y, a, w, length, f, dep, h, rail, rise, q):
    g = local(x, y, a)
    d = {}
    for k, u, v in [
        ("A", -f, 0),
        ("F", -f, dep),
        ("B", 0, 0),
        ("C", 0, -length),
        ("D", w, -length),
        ("T", -4.0, 3),
        ("Y", 7.0, 7.0),
    ]:
        z = rise * (-v / length) + (4.0 if k == "T" else 0.0)
        d[k] = g(u, v, h + z)
        d[k + "z"] = g(u, v, z)
        d[k + "p"] = g(u, v, h + z + rail)
        d[k + "1"] = g(u, v, h + z - 2.7)
        d[k + "2"] = g(u, v, h + z - 6.1)
        d[k + "3"] = g(u, v, h + z - 9.5)
    for j in range(3):
        d["wx" + str(j)] = g(w * q, -length, h + rise - 2.7 - 3.4 * j)
    return d


v = [
    (
        "R1197382",
        452,
        273,
        -565,
        -2092,
        7,
        "A:74,120 B:225,118,2 C:270,94 D:356,94 Cp:270,85 Dp:355,85 T:217,106,2 Cz:270,193,2 Dz:355,192,1.75 wx0:313,112 wx1:313,132 wx2:313,157 A1:74,136 A2:74,151 A3:74,169",
        dict(f=1.16, xy=43, noise=0.010, h0=1.55, sh=0.78, pitch=2.2, az=18.0),
    )
]


def run(**kw):
    return fit(p, model, v, **kw)


if __name__ == "__main__":
    run(detail=1)
    for keys in [
        ("A", "B", "F", "T", "A1", "A2", "A3"),
        ("Cp", "Dp", "T", "Cz", "Dz"),
        ("wx0", "wx1", "wx2", "A1", "A2", "A3"),
        ("A", "A1", "A2", "A3"),
    ]:
        r = run(show=False, omit=keys)
        print(keys, r.data["R1197382"][0][:4].round(1))
