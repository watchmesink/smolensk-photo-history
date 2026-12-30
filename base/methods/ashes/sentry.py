"""Check the eastern view of the cathedral. No imagery needed."""
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, local, project  # noqa: E402

pp = dict(
    x=(263.0, 0.75),
    y=(-150.0, 0.75),
    a=(37.5, 0.42),
    w=(11.41, 0.7),
    d=(11.65, 0.71),
    c=(31.0, 0.74),
    hh=(61.0, 1.61),
    sh=(52.8, 1.43),
    e=(42.0, 1.3),
    g=(45.0, 1.6),
    r=(19.8, 0.56),
)


def pts(x, y, a, w, d, c, hh, sh, e, g, r):
    f = local(x, y, a)
    return dict(
        H=f(c, 0.0, hh),
        Z=f(c + d, w, sh),
        J=f(c + d, -w, sh),
        F=f(c - d, -w, sh),
        E=f(c - d, w, sh),
        D=f(e, r, 30.0),
        L=f(e, -r, 30.0),
        B=f(0.0, -r, 30.0),
        D0=f(e, r, 0.0),
        L0=f(e, -r, 0.0),
        c1=f(g, -12.0, 23.0),
        c2=f(g, 0.0, 23.0),
        c3=f(g, 12.0, 23.0),
    )


marks = "H:108.5,54.0 J:86.3,62.4 Z:129.,59.0 D:145.5,106.0 L:70.3,105.0 c1:85.,113.,1.4 c2:108.,113.,1.3 c3:129.,114.,1.4 L0:71,151,3 D0:143.,151.,3 E:129.,61.,1.95 F:86.3,63.,1.95"


def call(x=625, y=115, **opts):
    v = [("A0260", 573, 362, x, y, 246, marks)]
    config = dict(
        xy=350.0,
        noise=0.0048,
        h0=-22.0,
        sh=7.0,
        f=1.30,
        dc=0.077,
        pitch=2.0,
        show=False,
    )
    r = fit(pp, pts, v, **{**config, **opts})
    cam, sd, res = r.data["A0260"]
    xp, yp = cam[:2]
    deg = (np.degrees(np.arctan2(xp - 287.0, yp + 131.0))) % 360
    print(
        round(r.cost, 1),
        *(round(float(z), 1) for z in [xp, yp, cam[3], deg, sd, cam[6], res]),
        end="  ",
    )
    pred = project(
        np.tile(r.cameras[0], (len(r.pts), 1)), np.array(list(r.pts.values()))
    )
    print("horizontal positions H Z J F E", *np.rint(pred[:5, 0]).astype(int))
    return r


if __name__ == "__main__":
    print(
        "Cost, x, y, yaw, angle from cathedral, conditional spread, focal / width, weighted residual"
    )
    r = call()
    for ff in [0.7, 1.0, 1.2, 1.4, 1.6, 2.0, 2.25]:
        call(f=ff, sf=0.09)
    for x, y in [
        (550, 88),
        (596, 91),
        (621, 92),
        (663, 97),
        (671, 150),
        (678, 201),
        (682, 256),
        (688, 360),
        (800, 305),
    ]:
        print("Near", x, y, end="  ")
        call(x, y, xy=4)
    print("Visibility test at crossings west of the axis")
    for x, y in [(-178, 146), (101, 100)]:
        dx = x - 287
        dy = y + 131
        dot = dx * np.cos(np.radians(37.5)) + dy * np.sin(np.radians(37.5))
        print(
            x, y, "signed distance from the centre along the axis", round(dot, 1), "m"
        )
