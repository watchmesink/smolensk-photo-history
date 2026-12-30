"""Oblique view of the center. Run with NumPy and SciPy installed."""
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, project  # noqa: E402

# Modern street junctions in local metres. Image coordinates on P2259985 at 837 x 558.
LANDMARKS = {
    "S": (61, -1301, 206, 310),
    "G": (99, -1204, 313, 337),
    "B": (142, -1045, 575, 371),
    "T": (176, -923, 783, 405),
    "L": (-116, -1046, 578, 245),
    "P": (-127, -1317, 248, 241),
    "D": (277, -1078, 497, 484),
    "K": (304, -956, 752, 523),
}
# Withheld roof corners of two surviving buildings, including assumed roof heights.
HOLDOUT = [(283, -1173, 18, 310, 438), (344, -1239, 18, 136, 505),
           (158, -1122, 19, 442, 348), (191, -1070, 19, 522, 369)]


def compare(x=650, y=-1125, uncertainty=320, omit=(), heights=None, dc=0.075):
    heights = heights or {}
    points = {k: [xx, yy, heights.get(k, 0)] for k, (xx, yy, u, v) in LANDMARKS.items()}
    marks = " ".join(f"{k}:{u},{v}" for k, (xx, yy, u, v) in LANDMARKS.items())
    photo = ("P2259985", 837, 558, x, y, 270, marks,
             dict(xy=uncertainty, h0=340, sh=160, noise=0.01, f=1.35, sf=0.42,
                  pitch=-31, sp=22, roll=9, dc=dc, az=30))
    r = fit({}, lambda: points, [photo], show=False, omit=omit, loss="linear")
    residual = np.sqrt((r.err**2).sum()/len(r.err))
    camera = r.cameras[0]
    controls = np.array(HOLDOUT)
    expected = project(np.tile(camera, (len(controls), 1)), controls[:, :3])
    roof_error = np.linalg.norm(expected - controls[:, 3:], axis=1)
    return camera[:5], residual, roof_error


if __name__ == "__main__":
    print("Trial | x y height bearing pitch | junction RMS (px) | four roof errors (px)")
    for name, options in [
        ("P1346725", dict(x=768, y=-1111, uncertainty=0.5)),
        ("P2259985", dict(x=550, y=-1141, uncertainty=0.5)),
        ("free", {}),
        ("free, wider crop prior", dict(dc=0.17)),
        ("free, uneven ground", dict(heights={"P": -4, "L": -5, "T": 2, "D": 3, "K": 5})),
        *[("omit " + k, dict(omit=[k])) for k in LANDMARKS],
    ]:
        pos, error, holdout = compare(**options)
        print(name, pos.round(1), round(error, 1), holdout.round(1))
