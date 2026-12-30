"""Petropavlovskaya (east, P) with Varvarinskaya (V) and belfry B (west).
Pre-restoration. Axis through both structures rotated against north.
W236385460 w97886916. Z zero for churchyard, railway to north slightly higher.
Widths / apsidal centres from footprints, elevations estimated from images.
"""
from geometry import fit, local, sensitivity

p0 = dict(
    X=(-793.85, 0.54),
    Y=(714.82, 0.54),
    a=(4.1, 0.85),
    pd=(8.1, 0.19),
    pw=(8.1, 0.13),
    roof=(14.5, 1.3),
    drum=(21.9, 1.55),
    tip=(29.2, 1.9),
    head=(11.7, 0.96),
    body=(10.7, 0.86),
    sill=(9.4, 0.78),
    step=(3.18, 0.39),
    px=(0.88, 0.59),
    pr=(3.4, 0.33),
    vx=(-20.35, 0.49),
    vd=(24.2, 0.91),
    vw=(8.37, 0.43),
    vh=(17.2, 1.3),
    vl=(14.5, 1.22),
    vg=(21.0, 1.37),
    ve=(26.4, 1.72),
    vt=(35.05, 2.1),
    vr=(3.36, 0.42),
    vxg=(0.96, 0.79),
    bx=(-36.2, 0.56),
    bw=(3.67, 0.33),
    be=(18.6, 1.4),
    bd=(26.05, 1.64),
    bt=(36.0, 2.18),
    br=(3.34, 0.4),
    st=(16.3, 1.2),
    sty=(4.2, 0.6),
    sx=(0.4, 0.74),
    sz=(7.04, 0.74),
    sta=(2.65, 0.45),
)


def model(
    X,
    Y,
    a,
    pd,
    pw,
    roof,
    drum,
    tip,
    head,
    body,
    sill,
    step,
    px,
    pr,
    vx,
    vd,
    vw,
    vh,
    vl,
    vg,
    ve,
    vt,
    vr,
    vxg,
    bx,
    bw,
    be,
    bd,
    bt,
    br,
    st,
    sty,
    sx,
    sz,
    sta,
):
    f = local(X, Y, a)
    q = {}

    def corner(n, x, y, z):
        q[n] = f(x, y, z)
        q[n + "0"] = f(x, y, 0.0)
        q[n + "c"] = f(x, y, z - 1.2)

    for g, x, r, ht, mid, lo in [
        ("P", px, pr, tip, drum, roof),
        ("V", vx + vxg, vr, vt, ve, vg),
        ("B", bx, br, bt, bd, be),
    ]:
        q[g] = f(x, 0, ht)
        q[g + "m"] = f(x, 0, mid)
        q[g + "b"] = f(x, 0, lo + (4.4 if g == "P" else 0))
        for sign, c in [(1, "N"), (-1, "S")]:
            for i, (dx, dy) in enumerate([(r, 0), (0, r * sign), (-r, 0)]):
                q[g + c + str(i)] = f(x + dx, dy, mid)
            q[g + c + "r"] = f(x, sign * r, mid)
    for sign, l in [(1, "N"), (-1, "S")]:
        corner(l + "E", pd, sign * pw, roof)
        corner(l + "W", -pd, sign * pw, roof)
        corner(l + "L", vx + vd / 2, sign * vw, vh)
        corner(l + "R", vx - vd / 2, sign * vw, vh)
        corner(l + "BE", bx + bw, sign * bw, be)
        corner(l + "BW", bx - bw, sign * bw, be)
        corner(l + "SA", bx + sx - sty * 0.75, sign * st, sz)
        corner(l + "SB", bx + sx + sty * 0.75, sign * st, sz)
        q[l + "A"] = f(bx + sx, sign * st, sta)
        corner(l + "Ap", pd + 0.23, sign * 5.7, head)
        corner(l + "Au", pd + 2.0, sign * 6.0, head - 0.64)
        q[l + "At"] = f(pd + 2.0, sign * 6.0, sill - 0.76)
        q[l + "Av"] = f(pd + 2.0, sign * 6.0, 1.0)
        q[l + "P1"] = f(pd - 2.85, sign * pw, roof)
        q[l + "P2"] = f(pd - 4.9, sign * pw, roof)
        for j in ("0", "1"):
            x = float(j) * 2.0 - 1
            q[l + "w" + j] = f(x, sign * pw, sill)
            q[l + "s" + j] = f(x, sign * pw, step)
        q[l + "j"] = f(pd - 2.7, sign * pw, body)
        q[l + "j0"] = f(pd - 2.7, sign * pw, 0.2)
        q[l + "k"] = f(pd - 2.65, sign * pw, step + 1.5)
        q[l + "g"] = f(pd - 2.65, sign * pw, roof - 2.69)
        q[l + "O"] = f(-5.83, sign * pw, sill)
        for j in range(7):
            x = vx + (j - 3) * vd / 7.45
            q[l + "v" + str(j)] = f(x, sign * vw, vl)
            q[l + "u" + str(j)] = f(x, sign * vw, sill - 0.23)
        q[l + "D"] = f(vx, sign * vw, 0.0)
    corner("Front", pd + 4.25, 0.0, head - 0.65)
    q["ApRoof"] = f(pd + 2.0, 0, head + 0.52)
    q["Window"] = f(pd + 4.17, 0, 5.68)
    q["Sdoor"] = f(bx - bw, 0, sta)
    q["Window0"] = f(pd + 4.17, 0, 1.0)
    return q


vs = [
    (
        "HC025",
        500,
        377,
        -773,
        690,
        320,
        "SE:298,78 SE0:299,308 SW:143,142 SW0:142,300 Sw1:218,176 Sw0:193,183 Ss1:217,250 Ss0:193,254 SO:153,197 Sj:268,170 Sj0:266,305 Sk:265,238 Sg:264,140 SAu:332,139 Front:393,155 Window:393,231 Window0:392,287 Pm:273,38 Pb:273,86,1.6 Vm:138,54 Vb:138,94,1.5 SL:119,83,1.9 SL0:124,301 SR:7,139,3",
        dict(noise=0.010),
    ),
    (
        "P536321",
        246,
        164,
        -777,
        734,
        218,
        "NE:135,20 NE0:135,151 NW:222,54 NW0:222,151 Nw1:174,67 Nw0:186,70 Ns1:174,116 Ns0:186,118 NO:209,80 Nj:155,66 Nk:155,104 Ng:154,54 NAu:102,51 Front:61,58 Window:61,105 Window0:61,138 NL:222,20",
        dict(noise=0.011),
    ),
    (
        "O5382563813912",
        405,
        500,
        -769,
        699,
        300,
        "SE:260,216 SE0:258,420 SW:137,298 SW0:140,415 Sw1:199,306 Sw0:180,313 Ss1:197,378 Ss0:182,380 SO:151,335,1.4 Sj:228,303 Sj0:226,418 Sk:226,357 Sg:226,280 SAu:305,271,1.8 Front:361,277 Window:359,358 Window0:358,400 P:254,99 Pm:256,196 Pb:255,222 V:150,157 Vm:149,220 Vb:148,247 B:99,216 Bm:95,269,2.1 SL:131,243 SL0:129,411 SR:70,301 SR0:71,407",
        dict(noise=0.010),
    ),
    (
        "C85048598",
        330,
        341,
        -776,
        695,
        309,
        "SE:147,_,1.4 SE0:147,272 Sw1:27,85 Ss1:28,191 Sj:97,88 Sj0:95,265 Sk:97,179 Sg:95,51 SAu:183,48,1.4 SAu0:182,272,1.5 Front:270,75 Window:268,154 Window0:268,243",
        dict(noise=0.013, dc=0.11),
    ),
    (
        "SBY565484",
        121,
        180,
        -776,
        695,
        330,
        "SE:102,12 SE0:97,124 SW:6,40 SW0:9,120 Sw1:59,62 Sw0:43,65 Ss1:58,102 Ss0:43,104 SO:22,71 Sj:83,61 Sk:82,95 SL:6,9 SL0:7,122",
        dict(noise=0.015, dc=0.119),
    ),
    (
        "SBY415211",
        130,
        180,
        -811,
        674,
        353,
        "V:42,12 Vm:42,52 Vb:42,65 P:92,41 Pm:92,69 Pb:92,77 SL:85,69 SL0:85,123 Sv6:77,80 Sv5:67,80 Sv4:57,80 Sv3:46,79 Sv2:35,79 Sv1:23,79 Su3:48,97 SO:93,101,2 SW:84,78,2",
        dict(noise=0.014, h0=1.64, sh=0.85),
    ),
    (
        "P265067",
        246,
        164,
        -801,
        656,
        351,
        "V:124,10 Vm:123,45 Vb:123,69 P:194,36 Pm:194,84 Pb:194,89 B:51,7 Bm:53,51 Bb:53,79 SL:170,82 SR:67,82 Sv6:159,91 Sv5:147,92 Sv4:133,93 Sv3:120,94 Sv2:106,92 Sv1:91,94 SE:208,99,2 Front:233,99,2",
        dict(noise=0.011),
    ),
    (
        "A0270",
        321,
        308,
        -835,
        651,
        24,
        "V:158,46 Vm:159,97 Vb:159,113 P:230,83 Pm:230,123 Pb:230,137 B:82,36 Bm:82,78 Bb:82,119 SL:230,123 SR:120,120 Sv6:217,141 Sv5:204,141 Sv4:191,141,2 Sv3:177,140 Sv2:162,140 Sv1:147,140 Sv0:132,140 SO:235,166,1.9 SBE:102,121,1.8 SBW:70,116,1.5 NBW:59,125,1.5",
        dict(noise=0.012),
    ),
    (
        "SBY534782",
        124,
        180,
        -858,
        738,
        131,
        "P:36,55 Pm:36,66,2 V:52,26 Vm:52,56 Vb:52,63 B:77,8 Bm:77,40 Bb:78,53 NL:23,79 NR:48,65 Nv1:41,77 Nv4:32,80 Nv6:25,85 SBW:99,61 SBW0:101,120 NBW:70,58 NBE:61,58 SSA:114,98,1.8 NSB:14,108,3 NSA:32,105,2 NA:25,116,2 Sdoor:88,112",
        dict(noise=0.014),
    ),
    (
        "A0633",
        585,
        361,
        -752,
        820,
        212,
        "P:71,49 Pm:70,126 Pb:70,151 V:191,22 Vm:192,104 Vb:191,139 B:284,43 Bm:283,122 Bb:284,157 NL:159,142 NL0:159,273 NR:301,157 NR0:300,269 NBW:315,160 NBW0:316,268 NE:36,176 NE0:36,281 NW:153,171 NW0:155,274 Nv0:282,184 Nv1:266,184 Nv2:248,183 Nv3:231,183 Nv4:212,181 Nv5:191,181 Nv6:171,181 Nu3:231,218 Nu6:171,219 NO:138,212 Nw1:91,213,2 NSA:339,240,1.8 Nsb:309,239,2".replace(
            "Nsb:", "NSB:"
        ),
        dict(noise=0.0075),
    ),
    (
        "C85048460",
        330,
        277,
        -790,
        627,
        346,
        "P:216,85 Pm:215,133 Pb:216,142 V:149,72 Vm:149,115 Vb:149,126 B:89,63 Bm:89,123 Bb:89,144 SL:172,142 SL0:172,200,2 SR:71,142 SW:176,158 SE:227,160 Sv0:79,157 Sv1:91,157 Sv2:103,157 Sv3:115,157 Sv4:127,157 Sv5:140,157 Sv6:154,157 Sw0:205,176 SO:184,175 Front:255,162,2",
        dict(noise=0.013),
    ),
    (
        "O5383537725209",
        229,
        229,
        -772,
        811,
        205,
        "P:40,19 Pm:40,74 Pb:40,97 V:120,9 Vm:120,55 Vb:120,78 B:186,15 Bm:185,67 Bb:186,86 NL:87,79 NL0:87,161 NR:197,87 NR0:197,160 NE:13,97 NE0:13,160 NW:80,99 NW0:80,161 NBW:210,88 NBW0:210,161 Nv0:184,103 Nv1:171,103 Nv2:158,102 Nv3:145,101 Nv4:131,100 Nv5:116,99 Nv6:101,99 Nu3:145,126 Nu6:101,126 NO:76,123 Nw1:46,123 Nw0:56,123",
        dict(noise=0.009),
    ),
    (
        "NT257793",
        240,
        157,
        -744,
        823,
        212,
        "P:83,25 Pm:83,59 Pb:83,68 V:137,12 Vm:137,49 Vb:137,60 B:184,22 Bm:184,57 Bb:184,72 NL:116,64 NL0:116,121,2 NR:188,71 NE:62,79 NW:111,80 NBE:174,70,2 NBW:198,74 Nv6:123,78 Nv5:133,78 Nv4:143,79 Nv3:153,80 Nv2:163,81 Nv1:172,83 Nv0:180,83 Nu4:143,96 Nu6:123,96 Nw1:86,92 Nw0:92,92 Front:44,85,2",
        dict(noise=0.009, h0=3.0, sh=1.5),
    ),
    (
        "A1394",
        336,
        352,
        -850,
        850,
        169,
        "P:64,80 Pm:65,111 Pb:65,126 V:124,56 Vm:124,96 Vb:124,111 B:183,58 Bm:183,97 Bb:183,117 NL:80,116 NR:165,120 NE:31,132 NW:80,133 NBE:166,120 NBW:195,119 Nv0:155,131 Nv1:144,131 Nv2:133,131 Nv3:122,131 Nv4:111,131 Nv5:100,131 Nv6:89,131 Nu5:100,148 Nu6:89,148 NO:73,147 Nw1:52,148 Nw0:58,148",
        dict(noise=0.007, h0=2.2, sh=1.23),
    ),
    (
        "O862794595097",
        229,
        229,
        -890,
        820,
        145,
        "P:69,59 Pm:69,91 Pb:69,102 V:110,28 Vm:110,72 Vb:110,89 B:159,21 Bm:159,68 Bb:159,85 NL:77,95 NR:131,88 NE:34,113 NE0:34,152 NW:77,110 NL0:77,153 NBE:143,90 NBW:160,86 SBW:180,91 NBW0:160,152 SBW0:180,152 NSA:135,128 NSB:118,137 NA:125,147 Sdoor:170,145",
        dict(noise=0.010, h0=2.2, sh=1.35),
    ),
    (
        "S796076",
        1200,
        785,
        -905,
        820,
        142,
        "P:418,296 Pm:418,395 Pb:418,420 V:534,208 Vm:534,343 Vb:534,366 B:668,187 Bm:667,333 Bb:666,366 NL:427,396 NL0:427,560 NR:607,375 NE:315,455,1.8 NE0:315,560,1.8 NW:425,441 NW0:425,560 NBE:616,385 NBW:667,374 SBW:725,386 NBW0:667,570,1.5 NSA:575,520 NSB:540,501,2 NA:559,546 Sdoor:694,536,2 Nv6:440,436 Nv5:465,433 Nv4:490,430 Nv3:514,428 Nv2:539,427 Nv1:564,426,2 Nu5:465,489 Nu6:440,489 NO:415,490 Nw1:356,499,2",
        dict(noise=0.006, h0=2.4, sh=1.28),
    ),
    (
        "SBY339784",
        180,
        130,
        -821,
        610,
        4,
        "P:92,33 Pm:92,46 Pb:92,48 V:71,25 Vm:71,40 Vb:71,46 B:49,25 Bm:49,41 Bb:49,48 SL:88,48 SR:56,47 SE:99,51 SBW:44,47",
        dict(noise=0.010),
    ),
    (
        "O5375483359513",
        229,
        229,
        -928,
        676,
        72,
        "V:74,85 Vm:75,113 Vb:75,119 B:64,78 Bm:64,108 Bb:64,120 SL:96,131 SR:84,124 SBW:67,120 NBW:48,124 SBE:80,124",
        dict(noise=0.011),
    ),
    (
        "P2526478",
        246,
        164,
        -888,
        754,
        112,
        "P:47,65 Pm:47,86,1.8 V:60,38 Vm:60,74 Vb:60,91 B:80,27 Bm:80,65 Bb:80,83 NL:27,96 NR:46,90 NE:20,112 NBE:70,91 NBW:75,85 SBW:101,91 NBW0:75,141 SBW0:101,144 NSA:37,134 NSB:21,134 NA:28,145 Sdoor:87,136 SSA:122,130 SSA0:123,142",
        dict(noise=0.009),
    ),
    (
        "O862794594329",
        229,
        229,
        -722,
        801,
        230,
        "P:119,40 Pm:119,87 Pb:119,97 V:159,33 Vm:159,73 Vb:159,85 B:187,50 Bm:188,87 Bb:188,104 NL:161,96 NL0:161,162 NR:199,103 NE:104,111 NE0:104,163 NW:161,112 NW0:161,161 NBE:190,101 NBW:212,110 Front:71,124 Front0:71,164 Window:71,145 Nv0:194,115 Nv1:189,114 Nv2:183,112 Nv3:177,111 Nv4:172,111 Nv5:167,109 Nv6:162,109",
        dict(noise=0.010),
    ),
]


def run(**kw):
    return fit(p0, model, vs, **kw)


if __name__ == "__main__":
    r = run(detail=0)
    sensitivity(
        run,
        [
            ("no B", dict(omit=["B", "Bb", "Bm"])),
            ("no tower tops", dict(omit=["P", "B", "V"])),
            ("no P", dict(omit=["P", "Pb", "Pm"])),
            ("no V", dict(omit=["V", "Vm", "Vb"])),
            ("no windows", dict(omit=[f"{l}v{i}" for l in "NS" for i in range(7)])),
            ("smaller viewpoint", dict(f=0.83)),
            ("longer lens", dict(f=1.69)),
            ("82°", dict(changes=dict(a=(8, 0.1)))),
            ("fixed walls", dict(level=0.5)),
            ("noisy", dict(level=0.81, dc=0.092, sh=1.65)),
            ("NW variables", dict(omit=["SSA", "NSA", "NSB", "NA", "Sdoor"])),
        ],
        only=[
            a[0]
            for a in vs
            if a[0]
            in "O5382563813912 C85048598 SBY565484 SBY415211 SBY534782 A0270 O5383537725209 NT257793 A1394".split()
        ],
        base=r,
    )
