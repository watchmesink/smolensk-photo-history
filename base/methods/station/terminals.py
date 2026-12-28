"""Two stations, separate platforms. Conditional layout before 1944.
Local grid used elsewhere. Numerical priors are estimates from the rail
spacing, the period station plan, reference shots and elevations.
"""
from geometry import local, project
import numpy as np

p0 = dict(
    cx=(-990.0, 5.6),
    cy=(883.6, 2.4),
    ori=(-1.5, 0.9),
    front=(24.0, 2.2),
    size=(63.0, 3.7),
    d=(19.0, 1.25),
    w=(13.3, 0.77),
    wing=(13.45, 1.1),
    recess=(1.74, 0.56),
    h=(10.1, 0.95),
    hc=(7.85, 0.73),
    g=(3.05, 0.49),
    wide=(2.72, 0.24),
    fa=(1.78, 0.18),
    arc=(5.28, 0.49),
    window=(4.12, 0.31),
    lower=(4.42, 0.34),
    upper=(8.25, 0.62),
    us=(6.18, 0.54),
    crest=(5.66, 0.47),
    clockx=(0.0, 0.39),
    clocky=(1.08, 0.67),
    clockh=(3.95, 0.51),
    col=(1.9, 0.45),
    window_y=(2.16, 0.52),
    arch_depth=(3.3, 0.96),
    east_gap=(0.41, 0.4),
    nr=(24.0, 2.5),
    mdiff=(0.0, 3.7),
    ns=(63.8, 5.0),
    nw=(11.6, 1.2),
    nh=(10.3, 1.0),
    nd=(17.4, 1.65),
    narc=(7.6, 0.72),
    nc=(8.55, 0.65),
    nx=(10.7, 1.25),
    nb=(1.3, 0.42),
    ng=(2.7, 0.58),
    npil=(9.85, 0.94),
    na=(5.28, 0.6),
    nrnd=(3.47, 0.5),
    cr=(1.23, 0.38),
    sh0=(1.65, 0.23),
)


def model(
    cx,
    cy,
    ori,
    front,
    size,
    d,
    w,
    wing,
    recess,
    h,
    hc,
    g,
    wide,
    fa,
    arc,
    window,
    lower,
    upper,
    us,
    crest,
    clockx,
    clocky,
    clockh,
    col,
    window_y,
    arch_depth,
    east_gap,
    nr,
    mdiff,
    ns,
    nw,
    nh,
    nd,
    narc,
    nc,
    nx,
    nb,
    ng,
    npil,
    na,
    nrnd,
    cr,
    sh0,
):
    s = local(cx, cy, ori)
    q = {}

    def a(key, x, y, z):
        q[key] = s(x, y - front, z)

    def corners(key, x, y, t=h):
        a(key, x, y, t)
        a(key + "0", x, y, 0.0)
        a(key + "l", x, y, col)

    for sign, side in ((-1, "W"), (1, "E")):
        # Central block, gable and platform
        corners(side + "C", sign * w / 2, 0)
        corners(side + "T", sign * size / 2, 0)
        corners(side + "B", sign * (size / 2 - wing), 0)
        corners(side + "c", sign * w / 2, recess, hc)
        corners(side + "b", sign * (size / 2 - wing), recess, hc)
        for j in range(3):
            r = sign * (w / 2 + (size / 2 - wing - w / 2) * (j + 0.5) / 3)
            a(side + "r" + str(j), r, recess, arc)
            a(side + "s" + str(j), r, recess, 0.65)
            a(
                side + "u" + str(j),
                sign * (size / 2 - wing / 2 + (j - 1) * 3.2),
                0,
                upper,
            )
            a(side + "d" + str(j), sign * (size / 2 - wing / 2 + (j - 1) * 3.2), 0, 0.0)
        a(side + "Lt", sign * (w / 2 - 1.88), 0, upper - 0.40)
        a(side + "Ll", sign * (w / 2 - 1.88), 0, us)
        for j in range(2):
            x = sign * wide * (j + 0.5)
            a(side + "D" + str(j), x, 0, window if j else lower)
            a(side + "G" + str(j), x, 0, 0.0)
        # Facing inwards
        for k, x, r in (
            ("K", size / 2, d),
            ("J", size / 2 - wing, d),
            ("H", w / 2, d + arch_depth),
            ("F", w / 2, d - recess),
            ("O", size / 2 - wing, d - recess),
        ):
            corners(side + k, sign * x, r, h if k in "KJH" else hc)
        a(side + "X", sign * size / 2, d / 2, upper)
        a(side + "Y", sign * size / 2, d / 2 + 0.299 * d, upper)
        a(side + "Z", sign * size / 2, d / 2 - 0.299 * d, upper)
        a(side + "key", sign * size / 2, d / 2, lower)
        a(side + "jr", sign * (size / 2 - wing / 2), d + east_gap, h + g)
        a(side + "jl", sign * (size / 2 - wing / 2), d + east_gap, upper)
        a(side + "jd", sign * (size / 2 - wing / 2), d + east_gap, 0.0)
        a(side + "j1", sign * (size / 2 - window_y), d, upper)
        a(side + "j2", sign * (size / 2 - wing + window_y), d, upper)
        a(side + "hr", sign * w / 2, d + arch_depth - 2.6, window + 0.8)
        for j in range(3):
            r = sign * (w / 2 + (size / 2 - wing - w / 2) * (j + 0.5) / 3)
            a(side + "v" + str(j), r, d - recess, arc)
            a(side + "v" + str(j) + "0", r, d - recess, 0.65)
    for i in range(-1, 2):
        x = fa * i
        a("U" + str(i + 1), x, 0, upper)
        a("V" + str(i + 1), x, 0, us)
    for k, t in [("Peak", h + g), ("Circle", h + 0.39), ("Lamp", crest)]:
        a(k, 0, 0, t)
    a("T", clockx, -clocky, clockh)
    a("T0", clockx, -clocky, 0.0)
    q["NN"] = s(mdiff, nr, narc)
    for sign, side in ((-1, "W"), (1, "E")):
        for x, y, n in (
            (ns / 2, nd, "s"),
            (ns / 2, 0, "n"),
            (ns / 2 - nw, nd, "e"),
            (ns / 2 - nw, 0, "w"),
        ):
            q["N" + side + n] = s(mdiff + sign * x, nr - y, nh)
            q["N" + side + n + "0"] = s(mdiff + sign * x, nr - y, 0)
        q["N" + side + "l"] = s(mdiff + sign * ns / 2, nr - nd * 0.766, nh - 1.617)
        for j in range(5):
            q["N" + side + str(j)] = s(
                mdiff + sign * ns / 2, nr - nd * (0.204 + 0.148 * j), nh - 1.7
            )
    a("AW", -0.3, d + arch_depth, 7.1)
    a("AV", -0.3, (front + nr - nd + d + arch_depth) / 2, 8.0)
    a("AE", -0.3, nr - nd + front, 7.1)
    a("WT1", -size / 2 + 1.0, 0, h - 0.45)
    a("WB1", -size / 2 + wing - 1.0, 0, h - 0.81)
    a("Cone", -size / 2 + wing / 2, d, h + 1.6)
    for sign, side in ((-1, "W"), (1, "E")):
        for j in range(3):
            q["N" + side + "k" + str(j)] = s(
                mdiff + sign * (ns / 2 - nw / 2 + (j - 1) * nw * 0.238), nr, nh - 1.6
            )
            q["N" + side + "a" + str(j)] = s(
                mdiff + sign * (nx / 2 + (ns / 2 - nw - nx / 2 - nrnd) * (j + 0.5) / 3),
                nr - nb,
                na,
            )
        for n, x, y, z in [
            ("M", nx / 2, nr, npil),
            ("O", nx / 2, nr - nb, nc - 0.5),
            ("I", ns / 2 - nw - nrnd, nr - nb + 0.45, nc - 1.2),
            ("R", ns / 2 - nw - nrnd / 2, nr - nb + 0.45, na),
            ("D", ng, nr, narc * 0.55),
        ]:
            q["N" + side + n] = s(mdiff + sign * x, y, z)
            q["N" + side + n + "0"] = s(mdiff + sign * x, y, 0.0)
        q["N" + side + "O2"] = s(mdiff + sign * nx / 2, nr, npil * 0.78)
        q["N" + side + "Half"] = s(mdiff + sign * nx / 2, nr, sh0)
        q["N" + side + "Base"] = s(mdiff + sign * (nx / 2 - 0.8), nr, sh0)
        a(side + "Hcl", -cr, 0, clockh)
    for name, x, y, z in [
        ("NT", mdiff, nr, nc + 0.48),
        ("ND", mdiff, nr, narc),
        ("NB", mdiff, nr, 0.0),
        ("Nring", mdiff, nr, 3.8),
    ]:
        q[name] = s(x, y, z)
    a("T2", -cr, -1.25, 4.35)
    a("T2o", -cr, 0, 4.35)
    a("D1", size / 2 - wing / 2 - 3.1, 0, 2.52)
    a("D2", size / 2 - wing / 2, 0, 2.52)
    return q


vs = [
    (
        "S803874",
        914,
        1200,
        -982,
        839,
        341,
        "WC:181,324 EC:742,246 Peak:435,113 Circle:442,267 U0:377,371 U1:442,360 U2:510,352 V0:383,467 V1:443,459 V2:511,452 WLt:281,395 ELt:620,358 WLl:281,477 ELl:618,440 WD1:296,536 WD0:400,518 ED0:506,512 ED1:620,525 Wr0:133,520 T:415,511,2.0",
        dict(noise=0.007, h0=1.38, sh=0.58, dc=0.046),
    ),
    (
        "A1238",
        241,
        314,
        -982,
        851,
        325,
        "U0:67,26 U1:100,13 U2:139,1,1.7 V0:66,86 V1:99,78 V2:138,71 WLt:30,49 WLl:30,95 ELl:210,51 WD1:28,142 WD0:80,125 ED0:139,112 ED1:217,111 WG1:30,252 WG0:82,253 EG0:141,257,2 T:69,101,2",
        dict(noise=0.012),
    ),
    (
        "A1048",
        207,
        292,
        -1000,
        847,
        28,
        "U0:56,27 U1:87,29 U2:114,34 V0:54,76 V1:85,79 V2:112,82 WD1:15,105 WD0:67,99 ED0:108,100,2 ED1:147,111 WG1:16,185 WG0:67,181 EG0:108,180 EG1:145,175 EC0:193,175 EC:187,17,1.7 T:104,88",
        dict(noise=0.011, h0=1.47, sh=0.52),
    ),
    (
        "A0925",
        467,
        328,
        -1005,
        850,
        42,
        "WC0:125,294 EC:354,53 EC0:353,270 U0:234,49 U1:260,52 U2:284,68 V0:232,105 V1:261,107 V2:286,111 WLt:186,43 WLl:185,94 WD1:188,151 WD0:243,147 ED0:283,154,2 ED1:317,160,1.5 T:296,138 Er0:365,166 Er1:391,170 Er2:419,178 EB:435,105 EB0:435,256,2 Wr0:41,122,2",
        dict(noise=0.014, h0=1.53, sh=0.61),
    ),
    (
        "P299720",
        452,
        337,
        -1031,
        844,
        63,
        "WB:163,31  Wu1:46,25 Wu0:127,46 Wd1:47,218,3 Wd0:123,206,3 Wb:168,68 Wc:267,93 Wr2:166,120,1.6 Wr1:209,126 Wr0:248,130 WC:284,66 WD1:299,145 WD0:318,146 ED1:349,147,1.5 U0:315,92 U1:324,93 U2:336,96 Peak:320,25 Circle:323,66 EC:365,77 T:346,137 Er0:382,145 Er1:399,148 EB:416,105",
        dict(noise=0.009, h0=1.38, sh=0.65),
    ),
    (
        "A0292",
        306,
        397,
        -1031,
        901,
        115,
        "WH:72,131 WH0:75,233 Whr:107,179 WF:119,151 Wv0:133,173 Wv1:147,169 Wv2:165,163 Wv00:134,222 Wv10:148,222 Wv20:165,221 WJ:166,117 WJ0:167,236 Wj2:177,132,2 Wjr:197,48 Wjl:203,114 Wjd:202,238 Wj1:245,103 WK:274,54 WK0:274,246",
        dict(noise=0.011, h0=1.6, sh=0.54),
    ),
    (
        "P308688",
        592,
        414,
        -935,
        894,
        240,
        "EH:492,110 EH0:490,277 Ehr:426,190 EF:403,146 Ev0:388,185 Ev1:372,178 Ev2:358,170 EJ:355,82 EJ0:355,273 Ej2:341,99,1.6 Ejl:310,92 EK:246,25 EK0:243,285,2 EX:73,84 ",
        dict(noise=0.011, h0=1.6, sh=0.54),
    ),
    (
        "A0917",
        414,
        311,
        -915,
        902,
        254,
        "ET:38,106 ET0:43,195 EK:164,102 EK0:164,203 EZ:63,127 EX:99,125 EY:137,123 EJ:200,118 EJ0:198,193 Ev2:210,158 Ev1:219,159 Ev0:228,160 EH:245,135 EH0:245,192,1.5 NEs:325,99 NEs0:324,204 NE4:355,121 AV:290,134",
        dict(noise=0.009, h0=1.62, sh=0.54),
    ),
    (
        "R339700",
        600,
        404,
        -1036,
        823,
        44,
        "WK:31,57,1.3 WJ:157,68,1.3 Wv0:225,122,1.36 Wv1:201,120,1.36 Wv2:177,120,1.6 WH:189,84,1.7 Wr1:340,114 Wr0:365,117 WC:386,76 U0:403,82 U1:411,80 U2:419,82 WD0:408,126 ED0:418,125 Peak:412,34 EC:438,92 EB:483,83 ET:514,101,2",
        dict(noise=0.008, h0=1.25, sh=0.44, roll=1.4, pitch=-0.7, sf=0.23),
    ),
    (
        "R339808",
        600,
        389,
        -1036,
        823,
        44,
        "WK:23,57,1.3 WJ:154,70,1.3 Wv0:223,123,1.36 Wv1:199,120,1.36 Wv2:175,120,1.6 WH:186,84,1.7 Wr1:343,114 Wr0:369,117 WC:390,75 U0:406,82 U1:414,80 U2:422,82 WD0:412,125 ED0:421,124 Peak:415,35 EC:443,92 EB:492,83 ET:519,101,2",
        dict(noise=0.008, h0=1.25, sh=0.44, roll=1.4, pitch=-0.7, sf=0.23),
    ),
    (
        "O5385187260184",
        500,
        342,
        -1003,
        926,
        148,
        "NEn:0,161,2 NEw:51,146 NEk0:34,175 NEk1:22,177 NEk2:10,181 NER:68,208 NEI:87,174 NEa2:111,206 NEa1:138,202 NEa0:165,200 NEO:191,154 NEM:188,116 NEM0:188,275 NED:217,211 NED0:217,275 NT:263,104 ND:260,144 NB:260,277 NWD:306,206 NWD0:306,278 NWM:347,61 NWM0:351,281 NWO:361,121 NWa0:409,155 NWa1:481,142",
        dict(noise=0.011, h0=1.48, sh=0.42),
    ),
    (
        "P299718",
        461,
        318,
        -930,
        924,
        243,
        "NEs:39,74 NEn:320,45 NEn0:325,281 NEw:400,95 NEw0:392,261 NE4:89,116 NE3:125,112 NE2:163,109 NE1:203,106 NE0:247,103 NEk2:339,108 NEk1:359,116 NEk0:376,125 NER:397,188 NEa2:424,196 NEa1:437,200",
        dict(noise=0.011, h0=1.7, sh=0.56),
    ),
    (
        "P1000726",
        438,
        341,
        -915,
        938,
        241,
        "NEs:120,60 NEn:263,56 NEn0:264,155 NEw:300,57 NEw0:300,150 NE4:144,81 NE3:166,80 NE2:187,79 NE1:206,79 NE0:226,77 NEk2:270,75 NEk1:281,76 NEk0:291,78 NER:304,111 NEa2:313,112 NEa1:323,112 NEa0:330,112 NEM:336,74 NEM0:336,142 NT:352,80 NWM:367,71",
        dict(noise=0.007, h0=3.0, sh=0.76),
    ),
    (
        "A0860",
        481,
        337,
        -964,
        855,
        286,
        "T2:48,85 T2o:70,86  WG1:64,181,1.7 WG0:73,183,1.6 ED0:84,96 ED1:94,92 U1:83,_,1.6 EC0:126,197 ECl:120,128 Er0:144,62 Er1:182,43 EB0:269,246,1.5 EBl:253,82 Ed0:390,277,2 D1:390,33,1.8",
        dict(noise=0.014, h0=1.5, sh=0.34),
    ),
    (
        "S254410",
        582,
        724,
        -1026,
        854,
        90,
        "WB:101,74 WB0:101,421,1.6 WBl:101,326,2 WC:152,174,2 WC0:158,374,2 Peak:156,126,2 EC:175,216,2 EC0:187,370,2 T2:195,277 EB:197,239,2 ET:222,245,2 ET0:224,358,2",
        dict(noise=0.011, h0=1.64, sh=0.45),
    ),
]


def priors(p, c):
    a = dict(zip(p0, p))
    q = []
    q.append(
        (a["cx"] + a["mdiff"] + 1.6 + 988.0) / 5.5
    )  # transverse location at head-on northern entrance
    q.append((a["front"] + a["nr"] - a["nd"] - a["d"] - a["arch_depth"] - 10.7) / 2.5)
    q.append((a["d"] - 0.307 * a["size"]) / 1.35)
    q.append((a["nd"] - a["d"]) / 1.15)
    # Approximate intersection of converging edges along the tracks. Perspective in the 1943 pair.
    x, y = np.cos(np.radians(a["ori"])), np.sin(np.radians(a["ori"]))
    van = np.array([[x, y, 0.0]] * 3) * 1.0e7
    for i, origin in zip(
        [8, 9, 14],
        [
            (716.0, 157.0, 101.0, 31.0),
            (720.0, 155.0, 101.0, 31.0),
            (258.0, 326.0, 17.0, 18.0),
        ],
    ):
        u, v = project(c[i : i + 1], van[:1])[0]
        q.extend([(u - origin[0]) / origin[2], (v - origin[1]) / origin[3]])
    return np.array(q)
