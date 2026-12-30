"""An oblique check of the street layout near the market, from numeric marks only."""
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, rays  # noqa: E402

# East, north, assumed height, image column, row, weight denominator.
# S834523, 1200 x 776 working copy. T = Tenishevoy 4, H = hospital, V = junction.
POINTS = {
    "Tf": (190.3, -1523.4, 17, 524, 152, 1),
    "Tb": (180.3, -1529.3, 17, 493, 152, 1),
    "Tg": (190.3, -1523.4, 0, 524, 194, 1.5),
    "Tn": (143.7, -1445.2, 17, 541, 141, 1.3),
    "Hf": (333.6, -1636.7, 13, 708, 180, 1),
    "He": (369.7, -1604.3, 13, 864, 174, 1),
    "Hg": (333.6, -1636.7, 0, 708, 226, 1.4),
    "Hi": (369.7, -1604.3, 0, 864, 216, 1.4),
    "Hw": (384.3, -1597.5, 13, 914, 176, 1.7),
    "V": (394.2, -1846.3, 0, 410, 434, 2.4),
}
# Approximate street center and the two partly hidden gable feet.
MARKS = {"mouth": (524, 238), "northern house": (602, 236), "southern house": (547, 281)}


def estimate(omit=(), dz=0, dh=0, dc=0.06):
    points = {}
    for k, (x, y, z, *_) in POINTS.items():
        points[k] = (x, y, z + (dh if z else 0) + (dz if k == "V" else 0))
    marks = " ".join(f"{k}:{u},{v},{w}" for k, (_, _, _, u, v, w) in POINTS.items())
    photo = ("S834523", 1200, 776, 600, -2110, 334, marks,
             dict(xy=240, h0=93, sh=70, az=18, pitch=-20, sp=15,
                  noise=0.004, dc=dc, roll=5, f=0.93, sf=0.42))
    r = fit({}, lambda: points, [photo], omit=omit, show=False, loss="linear")
    c = r.cameras[0]
    v = rays(np.tile(c, (len(MARKS), 1)), *np.array(list(MARKS.values())).T)
    print("RMS", round(float(np.sqrt((r.err**2).sum()/len(r.err))), 1), "px")
    ground = c[:3] - v * (c[2] / v[:, 2, None])
    for key, xyz in zip(MARKS, ground):
        print(" ", key, xyz[:2].round().astype(int).tolist())


if __name__ == "__main__":
    for name, options in [
        ("reference", {}), ("low road", dict(dz=-5)), ("high road", dict(dz=5)),
        ("low roofs", dict(dh=-1.5)), ("high roofs", dict(dh=1.5)),
        ("wider crop", dict(dc=0.15)), ("no road", dict(omit=["V"])),
    ]:
        print(name)
        estimate(**options)
