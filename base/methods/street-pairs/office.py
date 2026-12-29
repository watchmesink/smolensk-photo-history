"""Regional administration, present corner of 13A and 13 as a single estate.
First 5 upper windows on the west facade. Check distorted right side and
the assumption that the northern wing and present outlines coincide."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, local  # noqa: E402

p = dict(
    x=(-518.0, 1.7),
    y=(-1159.0, 1.7),
    rot=(-24.0, 2.8),
    street=(45.0, 4.0),
    wide=(13.0, 1.3),
    setback=(1.8, 0.7),
    proj=(2.7, 0.73),
    w=(3.25, 0.28),
    west=(49.0, 4.7),
    o=(4.8, 1.3),
    floor=(3.6, 0.24),
    base=(2.38, 0.43),
    top=(2.12, 0.32),
)


def model(x, y, rot, street, wide, setback, proj, w, west, o, floor, base, top):
    f = local(x, y, rot)
    z = {}
    h = base + 4 * floor + top
    for lab, X, Y, H in [
        ("A", wide - 1.0, -setback, h + 0.75),
        ("A1", wide - 1.0, -setback, 0.0),
        ("B", wide, -setback - street * 0.014, h - 0.2),
        ("C", wide + street, -setback - 1.6, h - 2.7),
        ("D", wide + street, -setback - 1.6, 0.0),
        ("E", 0.0, -proj, h),
        ("J", 0.0, -o - 4.58 * w, h),
        ("K", 0.6, -o - 4.58 * w, h - 1.72),
        ("L", -0.6, -west, h - 2.4),
        ("G", -0.6, -west, 0.0),
        ("R", -2.0, -o - 1.55 * w, base + 4 * floor - 1.55),
        ("Q", -2.0, -2.0, base + 4 * floor - 1.55),
    ]:
        z[lab] = f(X, Y, H)
    for j in range(5):
        for i in range(5):
            z[f"w{i+1}{j+1}"] = f(0.0, -o - i * w, base + j * floor)
    return z


def line(row, marks):
    return " ".join(f"w{i+1}{row}:{x},{y}" for i, (x, y) in enumerate(marks) if x)


v = [
    (
        "M371a",
        592,
        432,
        -549,
        -1149,
        126,
        "A:143,27 A1:142,284 C:58,144,2 D:54,288,2 E:210,44 J:389,72 K:389,90 L:563,111,1.6 G:568,289,2 R:281,114 Q:187,102 "
        + line(5, [(227, 86), (262, 90), (295, 96), (337, 102), (372, 106)])
        + " "
        + line(3, [(230, 166), (262, 171), (295, 171), (336, 176), (370, 179)])
        + " "
        + line(1, [(228, 261), (261, 262), (299, 264)]),
        dict(f=1.02, noise=0.0105, dc=0.11),
    ),
    (
        "P473434",
        592,
        395,
        -562,
        -1144,
        124,
        "A1:225,274 C:140,122,1.8 D:138,275,2 E:288,4,2 J:487,29 K:487,48 R:362,78 Q:275,70 "
        + line(5, [(309, 51), (349, 52), (389, 56), (430, 62), (464, 64)])
        + " "
        + line(3, [(312, 142), (349, 143), (389, 144), (431, 145), (464, 146)])
        + " "
        + line(1, [(312, 234), (350, 238), (392, 236), (432, 239)]),
        dict(f=1.23, noise=0.0105, dc=0.125),
    ),
]


def run(**kw):
    return fit(p, model, v, xy=22.0, **kw)


if __name__ == "__main__":
    run(detail=1)
    for cut in [("C", "D", "G", "L"), ("A", "A1", "B"), ("Q", "R")]:
        run(omit=cut)
