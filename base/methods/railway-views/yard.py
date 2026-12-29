"""Water tower at the freight station and the northern approaches.
A0139 and the two western pictures are only tested at district level.
Distances refer to the slope and track alignment, not an exact location.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, local  # noqa: E402

p = dict(
    wx=(631.0, 87.0),
    wy=(712.0, 39.0),
    wz=(19.0, 2.8),
    wmin=(6.1, 0.83),
    wmax=(7.1, 1.0),
    wg=(12.7, 1.9),
    wroof=(4.2, 1.4),
    hm=(61.0, 2.0),
    hh=(52.0, 2.0),
    ch=(31.0, 1.5),
    bh=(30.0, 2.4),
    zcat=(37.0, 6.0),
    house=(55.0, 7.0),
    dh=(28.0, 2.0),
    oh=(54.0, 6.0),
    v=(45.0, 4.0),
    ap=(62.0, 4.0),
    ab=(60.0, 6.0),
)


def model(
    wx, wy, wz, wmin, wmax, wg, wroof, hm, hh, ch, bh, zcat, house, dh, oh, v, ap, ab
):
    # Local axes for the cathedral facade, corner cupolas and bell tower.
    f = local(263.0, -150.0, 37.5)
    q = dict(
        A=f(41.8, 19.85, zcat + ch),
        B=f(0.0, 19.65, zcat + ch),
        B0=f(0.0, 19.65, zcat),
        H=f(30.8, 0, zcat + hm),
        D=f(42.7, 12.3, zcat + hh),
        E=f(18.9, 12.3, zcat + hh),
        F=f(18.9, -12.3, zcat + hh),
        J=f(42.7, -12.3, zcat + hh),
        G=(237.3, -144.9, zcat + bh),
    )
    q.update(
        U=(wx, wy, wz + wroof),
        U0=(wx, wy, 0.0),
        U1=(wx, wy, wg),
        U2=(wx, wy, wz),
        K=(-66.0, -506.0, house),
        V=(970.0, -16.5, v),
        O=(988.0, -394.0, oh),
        Z=(916.0, -211.0, ap - 16.0),
        DB=(924.0, 151.0, dh - 3.5),
        DD=(946.0, 149.0, dh),
        SP=(879.0, -636.0, ap),
        SA=(831.0, -618.0, ab),
        DP=(928.0, -38.0, v + 2.0),
    )
    for j, s in (("l", -1), ("r", 1)):
        q["gl" + j] = (wx - s * wmin * 0.5 * 0.77, wy + s * wmin * 0.5 * 0.64, wg - 1.0)
        q["gh" + j] = (
            wx - s * wmax * 0.5 * 0.77,
            wy + s * wmax * 0.5 * 0.64,
            wz - 0.75,
        )
        q["old" + j] = (
            wx - s * wmax * 0.5 * 0.78,
            wy - s * wmax * 0.5 * 0.63,
            wz - 0.9,
        )
    return q


arch = (
    "P175224",
    715,
    448,
    509,
    860,
    152,
    "V:370,138 O:484,142,1.5 DD:308,165 DB:329,179,1.3 DP:415,146,1.8 SP:602,143,1.8 U:160,125 U0:160,251,1.6 oldl:141,154 oldr:179,154 U1:160,180,1.4 U2:160,148,1.4",
    dict(sx=73.0, sy=30.0, h0=13.0, sh=3.0, pitch=-3.0, dc=0.069, f=1.35, noise=0.006),
)
east = (
    "A0139",
    710,
    538,
    750,
    877,
    209,
    "H:311,188 E:326,195 J:298,195 D:314,196,1.6 F:306,196,1.6 A:321,212,1.8 B:339,216 G:347,217 B0:338,237 K:427,225,2.1 U0:501,302,2.6 U2:501,210,1.5 U1:501,236 ghl:484,217 ghr:519,217 gll:487,243 glr:516,243",
    dict(sx=100.0, sy=47.0, h0=8.0, sh=4.0, dc=0.102, f=1.32, noise=0.004),
)
west = [
    (
        "A0144",
        710,
        465,
        -350,
        1015,
        155,
        "H:342,158 D:336,163 E:351,164 F:348,164,1.7 J:334,164,1.7 B:366,179 G:377,181 B0:366,198 SP:222,190,1.8 SA:229,192,2.5",
        dict(sx=139.0, sy=89.0, h0=12.0, sh=7.0, f=1.4, noise=0.004),
    ),
    (
        "A0275",
        710,
        441,
        -310,
        1130,
        156,
        "H:355,95 D:346,104 E:374,104 F:367,105 J:340,105 B:400,131 G:422,133 B0:400,165 SP:113,144,1.4 SA:128,151,1.8",
        dict(sx=167.0, sy=104.0, h0=14.0, sh=6.0, f=2.0, noise=0.0048),
    ),
    (
        "P697216",
        616,
        411,
        -316,
        981,
        153,
        "H:378,88 D:373,93 E:387,93 B:400,107 G:409,111 SP:263,109,1.7 SA:272,110,1.7",
        dict(sx=89.0, sy=68.0, h0=14.0, sh=8.0, f=1.2, noise=0.006),
    ),
    (
        "P875154",
        616,
        411,
        -278,
        1174,
        153,
        "H:402,133 D:396,137 E:413,138 B:429,151 G:445,158 SP:252,167,1.7",
        dict(sx=95.0, sy=83.0, h0=15.0, sh=7.0, f=1.55, noise=0.0055),
    ),
]


def run(v=[arch, east] + west, **opts):
    return fit(p, model, v, **opts)


if __name__ == "__main__":
    r = run(detail=["P175224", "A0139", "A0144", "A0275"])
    for tag, opt in [
        ("no old view", dict(v=[east] + west)),
        ("no K", dict(omit=["K"])),
        ("no tank", dict(omit="U U0 U1 U2 gll glr ghl ghr".split())),
        ("no SA", dict(omit=["SP", "SA"])),
        ("no G", dict(omit=["G"])),
        ("no heights", dict(omit=["U0", "U1", "U2", "B0"])),
        ("20% broader", dict(changes={"wmax": (8.5, 0.51), "wmin": (7.5, 0.5)})),
    ]:
        q = run(show=False, **opt)
        print(
            tag,
            *[
                q.data[k][0][[0, 1, 3]].round().astype(int)
                for k in ("A0139", "A0144", "A0275")
            ]
        )
