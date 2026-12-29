"""Two sides of the former school on 1st Krasninskaya, based on way 98882026.
Use only approximate widths. The southwest stair projection is not preserved
on the modern vector outline. Leave the opposite gables out to test the fit."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, local  # noqa: E402

p = dict(
    x=(-762.5, 1.4),
    y=(-1826.2, 1.4),
    ang=(15.0, 1.4),
    west=(29.6, 1.4),
    east=(39.2, 1.4),
    d=(17.0, 2.1),
    w=(56.0, 1.4),
    ew=(12.0, 1.0),
    ww=(11.9, 1.0),
    h=(11.1, 0.8),
    c=(7.85, 0.85),
    z=(3.45, 0.34),
    e=(2.0, 1.3),
    swf=(7.4, 1.2),
    stair=(3.95, 0.87),
    proj=(5.4, 1.85),
    bay=(3.0, 0.43),
    cap=(2.25, 1.25),
)


def model(x, y, ang, west, east, d, w, ew, ww, h, c, z, e, swf, stair, proj, bay, cap):
    f = local(x, y, ang)
    m = {}

    def mark(k, x, y, h):
        m[k] = f(x, y, h)
        m[k + "u"] = f(x, y, h - z * 0.51)
        m[k + "1"] = f(x, y, h - z * 1.12)
        m[k + "2"] = f(x, y, h - z * 2.00)
        m[k + "0"] = f(x, y, 0.23)

    mark("A", 0.0, 0.0, h)
    mark("B", swf, 0.0, h)
    mark("C", swf, -proj, h)
    mark("D", swf + stair, -proj, h)
    mark("E", swf + stair, 0.0, c)
    mark("F", 0.0, 8.5, h)
    for j in range(13):
        mark("s%d" % j, swf + stair + bay * (j + 0.65) + e, 0.0, c)
    mark("G", w, east, h)
    mark("H", w - ew, east, h)
    mark("I", w - ew, d, c)
    mark("J", ww, d, c)
    mark("K", ww, west, h)
    mark("L", 0.0, west, h)
    m["Gt"] = f(w, east, h + cap)
    m["Jr"] = f(ww, d, h)
    m["Ir"] = f(w - ew, d, h)
    for i in range(10):
        mark("n%d" % i, w - ew - (w - ww - ew) * (i + 0.54) / 10, d, c)
    return m


s = "A:191,44,1.3 B:279,63 C:383,46 D:430,58 A0:192,350,2 A1:192,165,1.5 A2:192,238 B1:278,176 B2:278,244 s0u:435,223,2 s4u:526,231,2 s8u:610,242,2 s12u:679,248,2"
n = "G:9,122,1.8 Gt:11,72,2 G0:2,314,2 H:215,135 H1:215,181 H2:215,241 H0:215,313,2 I:234,232,2 J:513,234 K:585,158 K0:585,312,2 J0:513,315,2 K1:585,217 K2:585,262 n0u:254,254,1.5 n4u:371,258,1.5 n9u:500,259,1.5"
v = [
    (
        "R1199620",
        690,
        475,
        -780,
        -1854,
        46,
        s,
        dict(az=18.0, xy=30, h0=1.6, sh=0.85, f=1.2, pitch=5.0, noise=0.013),
    ),
    (
        "R1199624",
        678,
        467,
        -736,
        -1750,
        187,
        n,
        dict(az=18.0, xy=30, h0=1.7, sh=0.8, f=1.1, pitch=4.5, noise=0.012),
    ),
]


def run(**kw):
    return fit(p, model, v, **kw)


if __name__ == "__main__":
    run(detail=1)
    for keys in [
        ("K", "K0", "K1", "K2", "J", "J0"),
        ("Gt", "G", "G0", "D", "C"),
        ("s0u", "s4u", "s8u", "s12u", "n0u", "n4u", "n9u"),
        ("A0", "H0", "G0", "J0", "K0", "K2", "B2", "H2", "A2"),
    ]:
        r = run(show=False, omit=keys)
        print(keys, *[s[0][:4].round(1) for s in r.data.values()])
        # Compare like-sized wings and a reversed courtyard.
    for w, e in [(29.6, 39.2), (34, 34), (39.2, 29.6)]:
        r = run(changes=dict(west=(w, 0.9), east=(e, 0.9)), show=False)
        print(w, e, round(r.cost, 2), r.data["R1199624"][0][:4].round(1))
