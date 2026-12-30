"""Four views across Krasny Ruchey, an overlapping photograph, and the reverse aerial.

The fit uses the station camera model, landmark readings and matching image rays.
No network or photograph files are needed.
"""

import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, local, project, rays


def load_rot(name):
    """Residuals for matching rays in the four archive photographs."""
    i, j, u, v, w, s = np.loadtxt(name).T
    ci, cj = i.astype(int), j.astype(int)

    def res(cams, k=1.6, bad=None):
        a, b = cams[ci], cams[cj]
        delta = rays(a, u, v) - rays(b, w, s)
        if bad is not None:
            delta[(ci == bad) | (cj == bad)] = 0.0
        return (delta * np.exp(0.5 * (a[:, 6] + b[:, 6]))[:, None] / k).ravel()

    return res


pa = dict(
    ground=(0.0, 1.5),
    hg=(31.8, 1.9),
    hr=(11.2, 1.4),
    hc=(8.0, 2.0),
    hcap=(25.0, 1.9),
    hz=(-6.0, 3.8),
    hl=(-14.0, 3.5),
    hw=(3.0, 1.5),
    hv=(-38.0, 4.0),
    hom=(4.8, 2.4),
)


def air(ground, hg, hr, hc, hcap, hz, hl, hw, hv, hom):
    f = local(263.0, -150.0, 37.5)
    q = {}
    for a, i, j in [
        ("A", 41.8, 19.65),
        ("AN", 43.0, 10.65),
        ("B", 0.0, -19.65),
        ("C", 41.8, -19.65),
        ("D", 0.0, 19.65),
        ("F", 47.0, -1.0),
        ("E", 46.0, -12.0),
        ("G", 46.0, 11.0),
    ]:
        q[a] = f(i, j, ground + hg)
        q[a + "0"] = f(i, j, ground)
        q[a + "m"] = f(i, j, ground + hg * 0.55)
    for name, x, y, z in [
        ("Gt", 343.1, -126.3, 1.0),
        ("W", 348.0, -133.5, 0.0),
        ("N", 308.2, -78.3, 0.0),
        ("NE", 341.8, -148.3, hr),
        ("A1", 320.4, -173.8, hr),
        ("A2", 315.5, -166.3, hr),
        ("A3", 323.0, -182.0, hr),
        ("A4", 321.8, -191.9, hr),
        ("A5", 313.9, -207.7, hr),
        ("A6", 308.2, -214.8, hr),
        ("S", 301.2, -217.2, hr),
        ("M", 302.0, -202.0, hcap),
        ("T", 237.6, -144.6, 32.0),
        ("Z", 214.0, -196.9, 8.0),
        ("U", 276.5, -208.1, hr),
        ("R", 286.0, -264.6, hc),
        ("R1", 274.5, -234.2, hc),
        ("R2", 277.0, -283.5, hc),
        ("X", 306.8, -220.5, hw),
        ("Y", 285.0, -286.9, hw + hz),
        ("Y1", 274.0, -297.5, hw + hz),
        ("Y2", 207.0, -321.4, hw + hl),
        ("BR", 274.0, 98.0, hv + 20.0),
        ("BA", 161.0, -82.0, -29.0),
        ("H", 215.0, -195.0, hc),
        ("E5", 234.0, -188.0, 17.0),
    ]:
        q[name] = (x, y, z)
        q[name + "0"] = (x, y, z - (hz - hl + 2.0 if name[0] == "Y" else hr))
    for i, x, y in [
        ("O1", 400.0, -216.0),
        ("O2", 427.0, -202.0),
        ("O3", 449.0, -203.0),
        ("O4", 492.0, -169.0),
        ("O5", 395.0, -259.0),
        ("O6", 435.0, -223.0),
        ("O7", 405.0, -107.0),
        ("O8", 382.0, -139.0),
        ("O9", 350.0, -267.0),
        ("O10", 452.0, -228.0),
        ("O11", 510.0, -223.0),
        ("O12", 537.0, -118.0),
        ("O13", 412.0, -225.0),
        ("O14", 387.0, -238.0),
    ]:
        q[i] = (x, y, -26.0 + hom)
    return q


va = [
    (
        "A1008",
        475,
        319,
        700,
        -23.0,
        256.0,
        "B:212,126,1.4 C:232,140 A:275,130 C0:232,172 A0:275,168 F0:252,173 N:307,175 Gt:242,188,1.4 W:233,185,1.4 NE:226,166 NE0:225,185 A3:175,157,1.5 A4:161,159,1.4 S:140,159,1.7 Y:57,177,1.55 M:154,130,2 nearN:150,210,1.9",
        dict(h0=238.0, sh=143.0, xy=235.0, noise=0.008, pitch=-25.0, f=1.5, roll=3.0),
    )
]

anames = {k: "air" + k for k in air(**{k: d for k, (d, s) in pa.items()})}
va[0] = tuple(
    list(va[0][:6])
    + [" ".join(("air" + k if not k.startswith("near") else k) for k in va[0][6].split()), va[0][7]]
)


p = dict(
    fg=(-8.0, 3.8),
    sg=(26.0, 2.4),
    sb=(17.0, 2.5),
    sp=(12.0, 1.4),
    vc=(10.0, 4.7),
    zg=(8.0, 2.8),
    bh=(9.0, 2.0),
    vd=(19.4, 1.3),
    wh=(451.0, 37.0),
    wy=(-194.0, 22.0),
    wa=(-11.0, 12.0),
    ww=(9.42, 1.51),
    wl=(20.5, 2.4),
    wz=(-26.0, 4.7),
    wg=(6.1, 0.78),
    wr=(2.7, 0.64),
    xh=(469.0, 28.0),
    yh=(-250.0, 29.0),
    zh=(-26.0, 5.4),
    xd=(26.0, 3.7),
    xw=(10.5, 1.65),
    xa=(-4.0, 16.0),
    xg=(6.8, 0.7),
    xr=(2.5, 0.57),
    ng=(3.05, 0.44),
    nx=(362.0, 28.0),
    ny=(-206.0, 14.0),
    nz=(-17.5, 5.0),
    nw=(9.4, 1.3),
    na=(2.0, 25.0),
    nl=(12.8, 2.1),
    kw=(3.7, 0.6),
    sx=(415.0, 23.0),
    sy=(-235.0, 21.0),
    sz=(-25.0, 4.0),
    sa=(-5.0, 17.0),
    sw=(9.5, 2.4),
    sd=(9.1, 2.1),
    sr=(3.7, 0.75),
    gx=(512.0, 31.0),
    gy=(-214.0, 27.0),
    gz=(-15.0, 6.5),
    hh=(8.0, 2.4),
    gy1=(-235.0, 29.0),
    gx1=(530.0, 46.0),
    gz1=(-16.0, 6.2),
    yb=(-163.0, 38.0),
    xb=(495.0, 43.0),
    zb=(-23.0, 6.0),
)


def core(
    fg,
    sg,
    sb,
    sp,
    vc,
    zg,
    bh,
    vd,
    wh,
    wy,
    wa,
    ww,
    wl,
    wz,
    wg,
    wr,
    xh,
    yh,
    zh,
    xd,
    xw,
    xa,
    xg,
    xr,
    ng,
    nx,
    ny,
    nz,
    nw,
    na,
    nl,
    kw,
    sx,
    sy,
    sz,
    sa,
    sw,
    sd,
    sr,
    gx,
    gy,
    gz,
    hh,
    gy1,
    gx1,
    gz1,
    yb,
    xb,
    zb,
):
    q = {
        "GT": (655.8, -309.1, fg + sg),
        "GL": (654.9, -297.8, fg + sp),
        "GR": (637.5, -315.6, fg + sp),
        "GE": (655.8, -309.1, fg + sg - 6.0),
        "GF": (655.8, -309.1, fg),
        "GB": (642.0, -321.7, fg + sb),
        "GA": (665.0, -296.0, fg + 8.8),
        "PL": (910.3, -203.9, zg),
        "PR": (921.8, -218.7, zg),
        "V": (970.0, -16.5, vc),
        "V0": (970.0, -16.5, vc - 13.0),
        "Vr": (970.0, -16.5 - vd / 2, vc),
        "Vl": (970.0, -16.5 + vd / 2, vc),
        "P": (916.1, -211.2, zg),
        "P0": (916.1, -211.2, zg - 13.0),
        "W": (916.0, -46.3, bh + 1.6),
        "L": (902.0, 20.0, -8.0),
        "L0": (889.0, 31.0, -23.0),
        "K": (883.0, 34.0, -11.0),
        "K0": (858.0, 45.0, -26.0),
        "H": (880.0, -251.0, zg + 1.5),
    }
    for j in range(14):
        q["W" + str(j + 1)] = (935.0 - 0.77 * j, -49.0 - 6.15 * j, zg - 4.0 - j * 0.04)
    a = local(wh, wy, wa)
    for k, x, y in [("A", -0.5, -0.5), ("B", -0.5, 0.5), ("C", 0.5, -0.5), ("D", 0.5, 0.5)]:
        for t, z in [("", wg), ("z", 0.0), ("u", wg - 2.0), ("l", wg - 4.9)]:
            q[k + t] = a(x * wl, y * ww, wz + z)
    q["T"] = a(-0.485 * wl, 0, wz + wg + wr)
    q["Tr"] = a(0.485 * wl, 0, wz + wg + wr)
    q["O"] = a(-0.5 * wl, -0.282 * ww, wz + wg - 1.71)
    for j in range(1, 8):
        q["w" + str(j)] = a((j - 4) * wl / 7.53, -0.5 * ww, wz + wg - 1.62)
        q["d" + str(j)] = a((j - 4) * wl / 7.53, -0.5 * ww, wz + wg - 4.8)
    a = local(xh, yh, xa)
    for k, x, y in [
        ("J", -0.5, -0.5),
        ("I", -0.5, 0.5),
        ("Q", 0.5, 0.5),
        ("Z", 0.5, -0.5),
        ("JM", -0.5, 0),
    ]:
        for t, z in [("", xg), ("z", 0.0), ("u", xg - 1.84), ("l", xg - 4.93)]:
            q[k + t] = a(x * xw, y * xd, zh + z)
    for j in range(1, 12):
        q["j" + str(j)] = a(-0.5 * xw, (6 - j) * xd / 11.73, zh + xg - 1.84)
        q["i" + str(j)] = a(-0.5 * xw, (6 - j) * xd / 11.73, zh + xg - 4.97)
    q["X"] = a(-0.51 * xw, 0, zh + xg + xr)
    q["Xr"] = a(-0.51 * xw, -2.61, zh + xg + 0.67)
    q["Xl"] = a(-0.51 * xw, 2.61, zh + xg + 0.67)
    q["Xm"] = a(-0.51 * xw, 0.0, zh + xg + 1.0)
    a = local(nx, ny, na)
    for k, x, y in [("N", -0.5, -0.5), ("M", -0.5, 0.5), ("F", 0.5, -0.5), ("R", 0.5, 0.5)]:
        q[k] = a(x * nl, y * nw, nz + kw)
    q["U"] = a(-0.2 * nl, 0.0, nz + kw + ng)
    a = local(sx, sy, sa)
    for k, x, y in [("h", -0.5, -0.5), ("e", -0.5, 0.5), ("r", 0.5, -0.5), ("n", 0.5, 0.5)]:
        q[k] = a(x * sd, y * sw, sz + sr)
    q["s"] = a(-0.17 * sd, -0.03 * sw, sz + sr + 2.0)
    q["G"] = (gx, gy, gz + hh)
    q["G1"] = (gx1, gy1, gz1 + hh)
    q["Y"] = (xb, yb, zb + 5.0)
    return q


v = [
    (
        "R1200502",
        418,
        600,
        310,
        -221.0,
        66.0,
        "V:263,73 Vl:252,73 Vr:274,73 V0:263,89,1.5 W:293,76,2 L:177,110,2 K:141,125,2.8 B:183,321,1.8 A:261,324 C:305,289 T:226,292,2.7 Tr:272,266 O:244,336 w1:267,326 w2:274,321 w4:285,311 w6:296,302 d7:300,315,1.9 Az:261,355,2 M:178,450 N:347,437 U:244,362,1.5 G:338,199 G1:364,235 Y:244,237",
        dict(h0=0.0, sh=3.0, noise=0.008, xy=34.0, pitch=-14.0, f=1.28),
    ),
    (
        "R1200498",
        414,
        600,
        310,
        -221.0,
        72.0,
        "A:186,203 B:109,185,1.35 C:240,166 T:145,168,2.5 Tr:209,147,1.7 O:164,214 w1:191,205 w3:207,194 w5:221,183 w7:235,175 d7:235,187,1.5 Az:186,239,2 I:327,172 J:462,205,3 X:388,163 Xl:370,174 N:247,320 M:83,310,1.3 U:157,244,1.5 G:272,79 G1:295,135 Y:178,120",
        dict(h0=0.0, sh=3.0, noise=0.009, xy=34.0, pitch=-24.0, f=1.28),
    ),
    (
        "R1200500",
        600,
        421,
        310,
        -221.0,
        92.0,
        "A:50,262 C:96,220 T:7,219,1.65 Tr:69,201,1.8 O:29,277 w1:54,263 w3:66,249 w5:77,239 w7:91,227 d7:91,243,1.65 I:185,194 J:327,195 X:248,166 Xl:228,183 Xr:270,183 Il:191,217 Jl:316,216 j4:220,203 j11:300,201 i9:286,218 Jz:326,220,1.6 N:134,366 U:14,301,3 G:118,127 G1:133,168 Y:25,171 s:243,240 e:190,271 h:282,270",
        dict(h0=0.0, sh=3.0, noise=0.0086, xy=34.0, pitch=-18.0, f=1.28),
    ),
    (
        "R1200496",
        424,
        600,
        310,
        -221.0,
        98.0,
        "P:61,96 PL:49,96 PR:74,96 P0:61,117 GT:365,16 GE:365,41 GF:365,110,1.7 GL:331,66,2 GR:395,68,2 GB:422,52,1.6 GA:317,84,1.5",
        dict(h0=0.0, sh=3.0, xy=34.0, pitch=-11.0, f=1.45, noise=0.0065),
    ),
    (
        "P464491",
        246,
        164,
        309.5,
        -222.4,
        86.0,
        "V:65,40 P:168,43 W:75,44,1.45 P0:168,49,1.6 A:43,119 C:60,110,1.2 O:38,122 I:94,104 J:144,105 X:119,97 Xl:111,101 Xr:126,101 N:44,150 G1:80,93 Y:37,89 s:110,118 e:90,125 h:126,125",
        dict(h0=0.0, sh=3.0, noise=0.009, xy=14.0, pitch=-7.0, f=1.39),
    ),
]

p.update(pa)


def model(**kw):
    sky = air(**{k: kw.pop(k) for k in pa})
    q = core(**kw)
    q.update({anames[k]: u for k, u in sky.items()})
    q["nearN"] = q["U"]
    return q


v.extend(va)


terms = load_rot(Path(__file__).with_name("overlap.dat"))


def extra(edge_ids, cams, sig=0.33, scale=0.033, edge=6.0, t=0.0, k=2.1, bad=None):
    a = cams[0]
    east, north = cams[edge_ids, :2].T
    t2 = cams[:4, 6]
    return np.r_[
        ((cams[1:4, :3] - a[:3]) / sig).ravel(),
        (t2 - t2.mean()) / scale,
        (east - 308.5 - (north + 220.5) * 0.5 - t) / edge,
        terms(cams, k, bad),
    ]


def run(*, edge=6.0, scale=0.033, sig=0.33, t=0.0, k=2.1, bad=None, vs=v, **kwargs):
    edge_ids = [i for i, view in enumerate(vs) if view[0] in ("R1200502", "P464491")]
    return fit(
        p, model, vs, extra=lambda b, c: extra(edge_ids, c, sig, scale, edge, t, k, bad), **kwargs
    )


spec = (
    "A1327",
    648,
    425,
    308.0,
    -219.0,
    88.0,
    "A:85,313 C:135,297 B:39,317,1.3 T:68,288,2 O:75,327,1.2 Az:85,350,2 I:181,275,1.6 J:301,273,1.25 X:244,257,1.3 Xl:228,268,1.7 Jz:299,301,1.7 P:343,151 PL:334,151 PR:353,151 GT:548,88 GE:548,117 GF:548,165,1.6 GL:517,134,2 GR:578,134,2 GB:587,127 GA:511,145,1.85",
    dict(h0=2.2, sh=3.0, noise=0.0093, xy=5.5, f=1.13, pitch=-6.0),
)

# Candidate roof at the foot of the hill in A1008, also visible on PastVu 604748.
# A-D are four eaves. T and Tr are the two ridge ends. Leave them out of the reference fit.
candidate = "B:177,237 A:165.7,237 C:165.8,256 D:178,259 T:170.6,234 Tr:171.6,252.4"


def with_roof(marks=candidate, **kwargs):
    views = v.copy()
    views[5] = v[5][:6] + (v[5][6] + " " + marks,) + v[5][7:]
    return run(vs=views, show=False, **kwargs)


def coverage(ref):
    """Report camera orientation and horizontal coverage through the image centre."""
    for i, (tag, width, height, *_) in enumerate(v[:4]):
        cam = np.tile(ref.cameras[i], (3, 1))
        ray = rays(cam, np.array([0, width / 2, width]), np.full(3, height / 2))
        yaw = np.degrees(np.arctan2(ray[:, 0], ray[:, 1]))
        print(tag, "left, centre, right", np.round(yaw, 1), "deg")
    i, j, u, y, w, s = np.loadtxt(Path(__file__).with_name("overlap.dat")).T
    p = ref.cameras[i.astype(int)]
    q = ref.cameras[j.astype(int)]
    chord = np.linalg.norm(rays(p, u, y) - rays(q, w, s), axis=1)
    mismatch = chord * np.exp(0.5 * (p[:, 6] + q[:, 6]))
    print("Matched rays, equivalent pixel error in working frames")
    for a, b in sorted(set(zip(i.astype(int), j.astype(int)))):
        err = mismatch[(i == a) & (j == b)]
        print(
            v[a][0],
            v[b][0],
            "pairs",
            len(err),
            "median and max",
            np.round([np.median(err), max(err)], 2),
        )


def test():
    ref = run(show=False)
    print("Exposure        East   North    Yaw")

    def report(name, b):
        x, y, _, yaw = b.cameras[0, :4]
        print(
            f"{name:28} {x:6.1f} {y:7.1f} {yaw:6.1f} {np.linalg.norm(b.cameras[0,:2]-ref.cameras[0,:2]):6.1f}"
        )

    for tag, (camera, *_) in ref.data.items():
        print(f"{tag:12} {camera[0]:7.1f} {camera[1]:7.1f} {camera[3]:6.1f}")
    print("R1200502                         East   North   Yaw   Shift (m)")
    print("In each variant the archive views still share a weak camera position constraint.")
    for name, args in [
        ("No oblique aerial", dict(vs=v[:5])),
        ("No 464491", dict(vs=v[:4] + v[5:])),
        ("No white house", dict(omit="A B C T Tr O Az w1 w2 w3 w4 w5 w6 w7 d7".split())),
        ("No St George", dict(omit="GT GL GR GF GA GB GE".split())),
        ("No Pozdnyakova", dict(omit="P PL PR P0".split())),
        ("No Veselukha", dict(omit="V V0 Vr Vl W".split())),
        ("Weak edge of plateau", dict(edge=140.0)),
        ("No overlap rays", dict(k=1.0e6)),
        ("Taller church", dict(changes={"sg": (31.0, 1.8)})),
        ("Add A1327", dict(vs=v + [spec])),
    ]:
        b = run(show=False, **args)
        report(name, b)
        if name == "Add A1327":
            print("  A1327 x, y, yaw", np.round(b.cameras[-1, [0, 1, 3]], 1))
    print("Candidate for the light house in the aerial. Test its position before using it.")
    tags = ("A", "B", "C", "D", "T", "Tr")
    measured = np.array(
        [[165.7, 237], [177, 237], [165.8, 256], [178, 259], [170.6, 234], [171.6, 252.4]]
    )

    def rooftop(b):
        pts = np.array([b.pts[tag] for tag in tags])
        projected = project(np.tile(b.cameras[5], (len(pts), 1)), pts)
        e = np.linalg.norm(projected - measured, axis=1)
        print("  Differences A B C D T Tr, px", np.round(e, 1))
        print(
            "  Estimated house x, y, length, width",
            np.round([b.par[q] for q in ["wh", "wy", "wl", "ww"]], 1),
        )

    rooftop(ref)
    with_candidate = with_roof()
    report("Include candidate roof", with_candidate)
    rooftop(with_candidate)
    report("Two eaves only", with_roof("A:165.7,237 C:165.8,256"))
    report("Roof but no St George", with_roof(omit="GT GL GR GF GA GB GE".split()))
    report("Roof but no Pozdnyakova", with_roof(omit="P PL PR P0".split()))
    coverage(ref)
    return ref


if __name__ == "__main__":
    test()
