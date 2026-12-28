"""Sensitivity test for four candidates. No photographs, files or network required."""
from geometry import fit, project, rays
import numpy as np
import terminals as t


v0 = [
    (
        "UFR267382a",
        336,
        220,
        -1048,
        831,
        34,
        "WK:162,57,1.3 WK0:162,165,1.25 WJ:261,63,1.35 WJ0:263,163,2.1 WH:288,81,1.8 Wv0:322,115,2 Wv1:303,113,2 Wv2:281,112,2",
        dict(h0=1.5, sh=0.75, sf=0.47, dc=0.19, noise=0.010, pitch=2.5),
    ),
    (
        "UFR267382b",
        264,
        220,
        -1048,
        831,
        61,
        "Wc:114,90 Wb:71,77,2 Wr1:86,113 Wr0:105,114 WC:123,66,1.5 U0:130,93 U1:135,93 U2:140,94 V0:130,111 V1:135,110 V2:140,112 WD0:134,122,1.5 WD1:127,121 ED0:145,125 ED1:150,127,1.6 Peak:136,44 Circle:136,70 EC:151,82,1.4 EC0:153,158,1.7 Er0:158,125 Er1:165,127,1.7 EB:185,94,1.45 EB0:185,157,1.3 ET:207,102,2 ET0:207,156,1.6",
        dict(h0=1.5, sh=0.75, sf=0.47, dc=0.19, noise=0.009, pitch=2.5),
    ),
]
vs = t.vs + v0

pp = dict(
    t.p0,
    offset=(7.67, 1.1),
    nextsep=(4.76, 0.81),
    gauge=(1.54, 0.085),
    ztrack=(-0.39, 0.19),
)


def layout(offset, nextsep, gauge, ztrack, **kw):
    return t.model(**kw)


def run(v=vs, tie=True, van=True, eps=0.075, people=1.77, rail=True, more=False, **kw):
    def pri(ps, c):
        p = dict(zip(pp, ps))
        q = list(t.priors(ps, c)) if van else list(t.priors(ps, c)[:4])
        a, b = c[-2:]
        if tie:
            q.extend((a[:3] - b[:3]) / [0.77, 0.77, 0.33])
            q.append((a[6] - b[6]) / eps)
        theta = np.radians(p["ori"])
        n = np.array([-np.sin(theta), np.cos(theta)])
        if people:
            # Feet, crown. Standing men on the same platform. Relative, uncertain.
            obs = np.array(
                [
                    (1, 178, 289, 166, 200),
                    (1, 133, 273, 130, 194),
                    (13, 288, 282, 279, 113),
                    (13, 351, 269, 339, 121),
                    (13, 208, 275, 212, 117),
                ]
            )
            cm = c[obs[:, 0]]
            below = rays(cm, *obs[:, 1:3].T)
            above = rays(cm, *obs[:, 3:].T)
            H = cm[:, 2] * (
                1.0
                - np.linalg.norm(below[:, :2], axis=1)
                * above[:, 2]
                / np.linalg.norm(above[:, :2], axis=1)
                / np.minimum(-1e-4, below[:, 2])
            )
            q.extend((H - people) / [0.19, 0.21, 0.15, 0.15, 0.19])
        if rail:
            # Rail heads along the southern platform and their vanishing lines.
            def track(i, fam, west, east, k):
                lines.append([i, fam, west[0], west[1], k])
                lines.append([i, fam, east[0], east[1], k])

            lines = []
            track(14, 0, (326, 406), (526, 548), 2.65)
            track(14, 1, (324, 380), (524, 470), 2.35)
            track(14, 2, (348, 361), (525, 400), 3.7)
            track(14, 3, (347, 356), (526, 387), 3.7)
            if more:
                track(2, 0, (20, 233), (180, 212), 2.5)
                track(2, 1, (20, 245), (180, 221), 2.5)
            i, f, x, y, k = np.array(lines).T
            cm = c[i.astype(int)]

            def coords(offset):
                proj = np.c_[
                    p["cx"] - n[0] * offset,
                    p["cy"] - n[1] * offset,
                    np.full(len(offset), p["ztrack"]),
                ]
                offs = np.r_[n[1], -n[0], 0.0]
                return project(cm, proj + 38.0 * offs), project(cm, proj - 12.0 * offs)

            ends = coords(
                p["front"]
                + p["offset"]
                + p["nextsep"] * (f // 2)
                + p["gauge"] * (f % 2 - 0.5)
            )
            delta = ends[0] - ends[1]
            a = x - ends[0][:, 0]
            b = y - ends[0][:, 1]
            q.extend(
                (a * delta[:, 1] - b * delta[:, 0]) / np.linalg.norm(delta, axis=1) / k
            )
        return np.array(q)

    pri.active = [
        j
        for j, k in enumerate(pp)
        if k
        in (
            "cx",
            "cy",
            "ori",
            "mdiff",
            "front",
            "nr",
            "nd",
            "d",
            "arch_depth",
            "size",
            "offset",
            "nextsep",
            "gauge",
            "ztrack",
        )
    ] + [len(pp) + 9 * i + j for i in [1, 2, 8, 9, 13, 14, 15, 16] for j in range(9)]
    return fit(pp, layout, v, **dict(dict(extra=pri), **kw))


def results(x, forced):
    print("Layout in meters. Distances are relative to the reference fit.")
    print(
        "Reference length %.2f m. Altered length %.2f m."
        % (x.par["size"], forced.par["size"])
    )
    print("Tag            x east     y north   bearing  altered shift")
    for k, (cam, sd, e) in x.data.items():
        delta = np.linalg.norm(cam[:2] - forced.data[k][0][:2])
        print(
            "%-13s %7.1f     %7.1f      %5.1f°    %5.1f m"
            % (k, cam[0], cam[1], cam[3], delta)
        )


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser(
        description="Test the position of two panels of a station panorama and the rail workers in 1943"
    )
    p.add_argument(
        "--length",
        type=float,
        default=64.0,
        help="Hypothetical length of the south building in meters",
    )
    p.add_argument(
        "--no-rails", action="store_true", help="Exclude rail head measurements"
    )
    p.add_argument(
        "--no-heights",
        action="store_true",
        help="Exclude assumptions about the height of bystanders",
    )
    p.add_argument(
        "--separate",
        action="store_true",
        help="Release the link between panorama panels",
    )
    args = p.parse_args()
    if not np.isfinite(args.length) or not 40 <= args.length <= 85:
        p.error("Choose a length from 40 to 85 meters.")
    options = dict(
        rail=not args.no_rails,
        people=0 if args.no_heights else 1.77,
        tie=not args.separate,
        show=False,
    )
    baseline = run(**options)
    changed = run(**options, changes={"size": (args.length, 0.55)})
    for r in baseline, changed:
        if not r.success:
            print("The solver did not converge. Treat this run as inconclusive.")
    results(baseline, changed)
