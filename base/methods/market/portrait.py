"""Color view of the white tower. Eastward view from north of the
other two cameras. Opposite return visible on the left of the front."""
import reproduce as tower

v = (
    "W196714",
    428,
    585,
    63.0,
    540.0,
    126.0,
    "Wqt:45,24 Wlt:108,12 Wrt:202,25 Wcu:153,57 Wqm:49,142,1.8 Wrm:197,148,1.55",
    dict(xy=17.0, az=29.0, h0=1.46, sh=0.42, pitch=-6.0, f=1.45, dc=0.136, noise=0.010),
)


def run(**kw):
    return tower.run(v=kw.pop("vs", tower.vv + [v]), **kw)


if __name__ == "__main__":
    r = run(show=False)
    print("x, y, height, bearing, pitch")
    print("base", r.data["W196714"][0][:5].round(1))
    for label, spec in zip(
        (
            "no ledge",
            "no garden",
            "orientation",
            "depth",
            "no vents",
            "long lens",
            "model uncertainty",
        ),
        (
            dict(omit=["Wrm", "Wqm"]),
            dict(vs=tower.vv[:-1] + [v]),
            dict(changes={"a": (-10.0, 3.0)}),
            dict(changes={"d": (5.5, 0.4)}),
            dict(omit=["Wcu"]),
            dict(vs=tower.vv + [(*v[:-1], dict(v[-1], f=2.15))]),
            dict(level=1.5),
        ),
    ):
        z = run(show=False, **spec)
        print(label, z.data["W196714"][0][:5].round(1))
    trial = (
        *v[:3],
        58.0,
        510.0,
        68.0,
        "Wlt:45,24 Wrt:108,12 Wkt:202,25 Wcu:153,57 Wlm:49,142,1.8 Wkm:197,148,1.55",
        v[-1],
    )
    r2 = run(vs=tower.vv + [trial], show=False)
    print(
        "same return test",
        round(r.cost, 2),
        round(r2.cost, 2),
        r2.data["W196714"][0][:5].round(1),
    )
