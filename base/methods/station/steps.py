"""More detailed version with the windows of the lower part, gallery
arches and stairs, including two prewar close-ups. Existing metadata only.
Horizontal scale in metres. Not survey quality.
"""
from geometry import fit, local, sensitivity
import gorodyanka as g

p = {
    **g.p0,
    "rk": (1.95, 0.44),
    "sd": (5.95, 0.63),
    "ra": (6.6, 0.57),
    "rr": (6.66, 0.47),
    "lf": (3.43, 0.5),
    "wf": (2.42, 0.42),
    "fa": (9.75, 0.65),
    "tx": (-0.14, 0.55),
    "tb": (12.0, 0.9),
    "rh": (5.9, 0.55),
}
p.update(
    st=(17.63, 0.67),
    sx=(0.4, 0.64),
    sz=(6.3, 0.77),
    sta=(2.91, 0.54),
    drum=(23.8, 1.3),
    ve=(27.9, 1.3),
    bd=(28.0, 1.4),
    vt=(37.0, 2.2),
    bx=(-35.53, 0.49),
    vw=(8.33, 0.25),
    bt=(38.0, 2.0),
)


def model(rk, sd, ra, rr, lf, wf, fa, tx, tb, rh, **kw):
    q = g.model(**kw)
    f = local(kw["X"], kw["Y"], kw["a"])
    bx = kw["bx"]
    sx = kw["sx"]
    st = kw["st"]
    sz = kw["sz"]
    sta = kw["sta"]
    for h, sign in [("S", -1), ("N", 1)]:
        for k, x, y, z in [
            ("sa", -0.5 * ra, st, sz),
            ("sb", 0.5 * ra, st, sz),
            ("sc", -0.5 * ra, st - sd, sz),
            ("sd", 0.5 * ra, st - sd, sz),
            ("sm", 0.0, st, sta),
            ("smx", -0.5 * ra, st - sd / 2, sta),
            ("smy", 0.5 * ra, st - sd / 2, sta),
            ("st", 0.0, st - sd / 2, sz + rk),
            ("t0", -0.48 * rr, kw["bw"], fa),
            ("t1", 0.0, kw["bw"], fa),
            ("t2", 0.48 * rr, kw["bw"], fa),
            ("sw", -0.5 * rr, kw["bw"] + (st - sd - kw["bw"]) * 0.5, (sz + fa) * 0.5),
            (
                "sl0",
                -0.5 * rr,
                kw["bw"] + (st - sd - kw["bw"]) * 0.28,
                (sz + fa) * 0.5 - 0.78,
            ),
            (
                "sl1",
                -0.5 * rr,
                kw["bw"] + (st - sd - kw["bw"]) * 0.71,
                (sz + fa) * 0.5 - 2.37,
            ),
            ("t3", 0.0, kw["bw"], wf),
        ]:
            q[h + k] = f(bx + sx + x, y * sign, z)
            q[h + k + "z"] = f(bx + sx + x, y * sign, 0.0)
        for j in range(7):
            pt = q[h + "v" + str(j)]
            q[h + "u" + str(j)] = (*pt[:2], kw["sill"])
            q[h + "d" + str(j)] = (*pt[:2], lf * 0.72)
        q[h + "wa"] = f(bx - kw["bw"], tx, tb)
        q[h + "Nw"] = f(bx, sign * kw["bw"], tb + 0.32)
        q[h + "Nf"] = f(bx, sign * kw["bw"], rh)
        for ln, z in [("l", -0.45), ("r", 0.45)]:
            q[h + "cap" + ln] = f(bx + sx + rr * z, (kw["bw"] + 0.92) * sign, fa + 1.06)
    q["Bc"] = f(bx - kw["bw"], tx, tb * 0.61)
    return q


v = [
    (
        "P420544",
        246,
        164,
        -844.0,
        735.0,
        128.0,
        "Nsa:67,53 Nsaz:67,148 Nsb:19,72 Nsbz:19,141 Nsc:134,66 Nscz:134,143 Nsm:44,105 Nsmx:102,105 Nst:74,31 Nt0:186,33,1.4 Nt0z:186,134 Nsw:164,49 Nsl0:180,66 Nsl1:147,90,1.65 NBW0:222,134",
        dict(noise=0.012, pitch=11.0, dc=0.092, xy=38.0),
    ),
    (
        "HC028",
        500,
        341,
        -850.0,
        695.0,
        78.0,
        "Ssa:420,174 Ssaz:417,292 Ssc:304,180 Sscz:304,288 Ssmx:361,227 Sst:369,127 St0:180,99,2.1 St0z:181,267,2 Ssw:255,135 Ssl0:207,164,1.8 Ssl1:267,199,1.8 SBW0:115,275,2.4",
        dict(noise=0.011, pitch=6.0, dc=0.09, xy=38.0),
    ),
    (
        "P391498",
        246,
        164,
        -816.0,
        637.0,
        6.0,
        "B:65,11 Bm:65,40 SBW:54,62 SBE:75,62 V:115,14 Vm:115,41 Vb:115,55 P:164,33 Pm:164,56 Pb:164,68 SR:76,65 SL:150,65 SL0:150,112 SR0:76,111 SW:150,79 SE:183,79 Sv0:84,76 Sv1:94,76 Sv2:104,76 Sv3:114,76 Sv4:123,76 Sv5:132,76 Sv6:141,76 Su0:84,90 Su2:104,90 Su5:132,90 SNw:65,75,1.5",
        dict(noise=0.0075, dc=0.093, xy=43.0),
    ),
    (
        "A0270",
        321,
        308,
        -847,
        652,
        24,
        "V:158,46 Vm:159,84 Vb:159,110 P:228,83 Pm:229,112 Pb:229,133 B:80,35 Bm:81,77 Bb:82,114 SL:229,125 SR:120,121 Sv6:217,141 Sv5:205,141 Sv3:177,140 Sv2:162,140 Sv1:147,140 Sv0:132,140 Su6:218,164 Su5:205,165 Su0:133,166 SO:235,166,1.9 SBE:102,121,1.8 SBW:70,118,1.5 NBW:59,128,1.5 SNw:91,142,1.4 Bc:66,164,1.6 Scapl:91,151,1.6 Scapr:112,151,1.6 SE:269,146,1.9 SE0:270,204,2",
        dict(noise=0.0105, h0=2.2, sh=1.6, dc=0.079),
    ),
    (
        "O5383537725209",
        229,
        229,
        -795.0,
        797.0,
        192.0,
        "P:40,19 Pm:40,56 Pb:40,86 V:120,9,1.6 Vm:120,43 Vb:120,70 B:186,15 Bm:185,56 Bb:186,83,1.4 NL:87,79 NL0:87,161 NR:197,87 NR0:197,160 NE:13,97 NE0:13,160,1.3 NW:80,99,1.7 NW0:80,161,1.7 NBW:210,88 NBW0:210,161 Nv0:184,103 Nv1:171,103 Nv2:158,102 Nv3:145,101 Nv4:131,100 Nv5:116,99 Nv6:101,99 Nu6:101,123 Nu5:116,123 Nu4:131,123 Nu3:145,123 Nu2:158,123 Nu1:171,123 Nu0:184,123 NO:76,123 Nw1:46,123 Nw0:55,123 Nj:28,121,1.6 Nj0:28,160,1.8 Nd0:184,148 Nd2:159,148 Nd4:131,148 Nd6:101,149 Nsl1:211,145,1.75 Nst:221,126,1.4 Nsm:226,151,1.5 Nsb:215,139,1.8",
        dict(noise=0.0077, h0=1.8, sh=1.18, dc=0.074),
    ),
    (
        "NT257793",
        240,
        157,
        -787.0,
        807.0,
        192.0,
        "P:83,25 Pm:83,49 Pb:83,66 V:137,12 Vm:137,40 Vb:137,59 B:184,22 Bm:184,48 Bb:184,66 NL:116,64 NL0:116,121,2 NR:188,71 NE:62,79 NW:111,80 NBE:174,70,2 NBW:198,74 Nv6:123,78 Nv5:133,78 Nv4:143,79 Nv3:153,80 Nv2:162,81 Nv1:171,82 Nv0:180,83 Nu6:123,95 Nu5:132,96 Nu4:143,96 Nu3:153,97 Nu2:162,97 Nu1:171,97 Nu0:180,98 Nw1:86,92 Nw0:92,92 Nj:72,92,1.4 Front:44,85,2 NO:107,94",
        dict(noise=0.0079, h0=3.0, sh=1.5, dc=0.048),
    ),
    (
        "A0633",
        585,
        361,
        -752.0,
        825.0,
        213.0,
        "P:71,49 Pm:70,109 Pb:70,151 V:191,22 Vm:192,82 Vb:191,132 B:284,43 Bm:283,105 Bb:284,150 NL:159,142 NL0:159,273 NR:301,157 NR0:300,269 NBW:315,160 NBW0:316,268 NE:36,176 NE0:36,281 NW:153,171 NW0:155,274 Nv0:282,184 Nv1:266,184 Nv2:248,183 Nv3:231,183 Nv4:212,181 Nv5:191,181 Nv6:171,181 Nu3:231,218 Nu6:171,219 NO:138,212 Nw1:91,213,2 Nsa:351,236 Nsb:322,235 Nsm:340,256 Nst:339,218 Nsl1:319,226,1.5 Nd0:282,249 Nd2:248,250 Nd4:212,251 Nd6:171,251",
        dict(noise=0.007, h0=2.5, sh=1.16),
    ),
] + [g.vs[k] for k in (0, 1, 2, 5, 6, 8, 10, 18)]


def run(**kwargs):
    return fit(p, model, v, **kwargs)


if __name__ == "__main__":
    b = run(show=False)
    names = ["A0270", "NT257793", "O5383537725209", "SBY415211"]
    print({k: str(b.data[k]) for k in names})
    tests = [
        ("no tips", dict(omit=["P", "B", "V"])),
        ("no B", dict(omit=["B", "Bb", "Bm"])),
        ("no V", dict(omit=["V", "Vb", "Vm"])),
        ("no P", dict(omit=["P", "Pb", "Pm"])),
        ("no upper windows", dict(omit=[f"{l}v{i}" for l in "NS" for i in range(7)])),
        (
            "no low windows",
            dict(omit=[f"{l}{q}{i}" for l in "NS" for q in "ud" for i in range(7)]),
        ),
        ("no stairs", dict(omit=["Nsm", "Nsb", "Nst", "Nsl1"])),
        ("smaller viewpoint", dict(f=0.83)),
        ("longer lens", dict(f=1.69)),
        ("82° compass", dict(changes=dict(a=(2.0, 0.1)))),
        ("fixed walls", dict(level=0.5)),
        ("noisy", dict(level=0.81, dc=0.092, sh=1.65)),
        ("NW variables", dict(omit=["SSA", "NSA", "NSB", "NA", "Sdoor"])),
        ("shifted pole", dict(changes=dict(vxg=(3.25, 0.25)))),
        ("narrower", dict(changes=dict(vw=(8.32, 0.1), pd=(8.1, 0.07)))),
    ]
    sensitivity(lambda **kw: run(**kw, seed=b.x), tests, only=names, base=b)
