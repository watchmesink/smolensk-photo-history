"""Freight yard, a second view of the tower. Observations only."""
from math import atan2, degrees
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "railway-views"))
from yard import arch, east, west, run  # noqa: E402

en = "H:228,21 E:256,33 J:201,32 D:236,35,1.8 F:218,34,1.8 A:245,73,2 B:281,78 G:295,82 B0:278,121,1.8 K:434,107,3 U2:489,72,1.5 U1:489,125 ghl:455,79 ghr:522,79 gll:460,136 glr:515,136"
tank = (
    "A0727",
    552,
    571,
    682,
    898,
    203,
    en,
    dict(sx=115.0, sy=51.0, h0=6.0, sh=3.0, dc=0.103, f=2.9, sf=0.47, noise=0.006),
)
ref83 = [arch, east] + west + [tank]
if __name__ == "__main__":
    r = run(ref83, detail=["A0727"])
    for name, cfg in [
        ("no old view", dict(v=[east] + west + [tank])),
        ("no train 1", dict(v=[arch] + west + [tank])),
        ("no K", dict(omit=["K"])),
        ("no tank", dict(omit="U U0 U1 U2 gll glr ghl ghr".split())),
        ("no G", dict(omit=["G"])),
        ("no heights", dict(omit=["U0", "U1", "U2", "B0"])),
        ("20% broader", dict(changes={"wmax": (8.5, 0.51), "wmin": (7.5, 0.5)})),
    ]:
        q = run(show=False, **{"v": ref83, **cfg})
        print(
            name,
            *[
                q.data[k][0][[0, 1, 3]].round().astype(int)
                for k in ("A0727", "A0139")
                if k in q.data
            ],
        )
    for x, y in [(-138, 845), (390, 840), (709, 896), (955, 883)]:

        def angle(pt):
            return degrees(atan2(r.pts[pt][0] - x, r.pts[pt][1] - y)) % 360

        print(
            "Site",
            x,
            y,
            "clockwise angle from cathedral to water tower",
            round((angle("U") - angle("H") + 180) % 360 - 180, 1),
        )
    for x, y in [(420, 840), (708, 895), (950, 890)]:
        alt = (*tank[:3], x, y, 204, tank[6], dict(tank[7], sx=300.0, sy=170.0))
        q = run(v=[arch, east] + west + [alt], show=False)
        print(
            "Loose start",
            x,
            y,
            "cost",
            round(q.cost, 1),
            "estimate",
            q.data["A0727"][0][[0, 1, 3]].round().astype(int),
        )
