"""Identify the left block independently in two views of Bakunina Street.

Reuses the station pinhole solver. Run from the repository root with numpy
and scipy installed. No image, map, or network access.
"""
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, project, readings

# Means and standard deviations for model uncertainty, in metres except scale.
SHAPE = {
    "scale": (1.0, .092),
    "step": (1.1, 2.1),
    "h5": (0., 2.),
    "h_left": (0., 1.7),
    "south": (0., 4.),
    "north": (0., 3.8),
    "length5": (0., 12.),
    "length7": (0., 4.),
    "east5": (0., 3.2),
}
# al and a mark the near end. ab marks the break in the receding wall.
# b, bc, bt are corners of the tall portion of No. 7. c is its lower end.
# R and S bound the south front of No. 5. U is on its long return.
BLOCKS = {
    9: [(-671, -499), (-657, -501), (-648, -432)],
    12: [(-707, -458), (-695, -460), (-696, -387)],
}
VIEWS = [
    ("M361b", 642, 444, -268, -586, 301,
     "a:36,94 ab:181,94,1.8 b:190,82 bc:204,82 bt:228,82 btb:228,141,1.3 "
     "c:311,106 cb:311,140 R:329,103 Rb:329,139,1.6 S:405,104 Sb:405,147,1.8 "
     "U:496,110,1.6 Ub:496,155,2",
     dict(f=1.48, h0=19., sh=7., noise=.013, xy=125., pitch=-7.)),
    ("R784512", 642, 416, -514, -635, 327,
     "al:61,148 a:83,146 ab:250,140,1.8 b:293,134,1.5 bc:343,131 "
     "bt:365,131 btb:365,207 c:415,147,2 R:422,149 Rb:422,202,1.5 "
     "S:559,148 Sb:559,203,1.3 U:611,154,1.6 Ub:611,200,2",
     dict(f=1.38, h0=17., sh=6., noise=.012, xy=87., pitch=-5.)),
]
LEFT = ("al", "a", "ab")


def make_model(number):
    def model(scale, step, h5, h_left, south, north, length5, length7, east5):
        points = {
            "b": (-657., -413., 22.), "bc": (-636., -414., 22.),
            "bt": (-635., -404., 22.), "c": (-640., -361. + length7, 15.2),
            "R": (-652., -341., 18. + h5), "S": (-600., -339., 18. + h5),
            "U": (-601. + east5, -255. + length5, 17. + h5),
        }
        for key, (x, y) in zip(LEFT, BLOCKS[number]):
            points[key] = (x, y + (north if key == "ab" else south), 18. + h_left)
        coords = {}
        for label, (x, y, z) in points.items():
            coords[label] = (x, y, z * scale)
            coords[label + "b"] = (x, y, step if label == "c" else -.4 if label in "RSU" else 0.)
        return coords
    return model


def test(views):
    for number in BLOCKS:
        model = make_model(number)
        fit_all = fit(SHAPE, model, views, show=False)
        held = fit(SHAPE, model, views, omit=LEFT, show=False)
        print(f"No. {number}, joint cost {fit_all.cost:.2f}")
        for view, cam, blind in zip(views, fit_all.cameras, held.cameras):
            obs = readings(view[6])
            labels = [k for k in LEFT if k in obs]
            xyz = np.array([held.pts[k] for k in labels])
            pred = project(np.tile(blind, (len(labels), 1)), xyz)
            delta = pred[:, 0] - np.array([obs[k][0] for k in labels])
            error = np.sqrt(np.mean(delta ** 2))
            print(f"  {view[0]}  x {cam[0]:.1f} y {cam[1]:.1f} bearing {cam[3]:.1f} "
                  f"held-out horizontal RMS {error:.1f} px")


if __name__ == "__main__":
    print("Loose camera priors")
    test(VIEWS)
    print("Assuming the institute and the new building at 6/25")
    test([(v[0], v[1], v[2], x, y, v[5], v[6], dict(v[7], xy=sigma))
          for v, (x, y, sigma) in zip(VIEWS, [(-288, -597, 6), (-490, -637, 10)])])
