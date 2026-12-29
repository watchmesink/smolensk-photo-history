"""Vorovskogo to Bakunina, looking west and northwest. No. 7 tower and
the separation from no. 5. Try alternative roof terminations and leave
out either end of the skyline. Plan positions based on current outlines.
Some parts of the estate have been rebuilt."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit  # noqa: E402

p = dict(
    dim=(1.0, 0.092),
    north_level=(1.1, 2.1),
    f5=(0.0, 2.0),
    f9=(0.0, 1.7),
    d9=(0.0, 4.0),
    w9=(0.0, 3.8),
    last=(0.0, 12.0),
    a=(0.0, 4.0),
    ex=(0.0, 3.2),
)


def model(dim, north_level, f5, f9, d9, w9, last, a, ex):
    z = {}
    for k, x, y, top, base in [
        ("al", -671.0, -499 + d9, 18.0 + f9, 0.0),
        ("a", -657.0, -501.0 + d9, 18.0 + f9, 0.0),
        ("ab", -648.0, -432.0 + w9, 18.0 + f9, 0.0),
        ("b", -657.0, -413.0, 22.0, 0.0),
        ("bc", -636.0, -414.0, 22.0, 0.0),
        ("bt", -635.0, -404.0, 22.0, 0.0),
        ("c", -640.0, -361.0 + a, 15.2, north_level),
        ("R", -652.0, -341.0, 18.0 + f5, -0.4),
        ("S", -600.0, -339.0, 18.0 + f5, -0.4),
        ("T", -599.0, -317.0, 18.0 + f5, -0.4),
        ("U", -601.0 + ex, -255.0 + last, 17.0 + f5, -0.4),
        ("V", -605.0 + ex, -235.0 + last, 18.0 + f5, -0.4),
    ]:
        z[k] = (x, y, top * dim)
        z[k + "b"] = (x, y, base)
    return z


v = [
    (
        "M361b",
        642,
        444,
        -268,
        -586,
        301,
        "a:36,94 ab:181,94,1.8 b:190,82 bc:204,82 bt:228,82 btb:228,141,1.3 c:311,106 cb:311,140 R:329,103 Rb:329,139,1.6 S:405,104 Sb:405,147,1.8 U:496,110,1.6 Ub:496,155,2.",
        dict(f=1.48, h0=19.0, sh=7.0, noise=0.013, xy=125.0, pitch=-7.0),
    ),
    (
        "R784512",
        642,
        416,
        -514,
        -635,
        327,
        "al:61,148 a:83,146 ab:250,140,1.8 b:293,134,1.5 bc:343,131 bt:365,131 btb:365,207 c:415,147,2. R:422,149 Rb:422,202,1.5 S:559,148 Sb:559,203,1.3 U:611,154,1.6 Ub:611,200,2.",
        dict(f=1.38, h0=17.0, sh=6.0, noise=0.012, xy=87.0, pitch=-5.0),
    ),
]


def run(**kw):
    return fit(p, model, v, **kw)


if __name__ == "__main__":
    run(detail=0)
    for cut in [("U", "Ub"), ("ab", "a", "al"), ("b", "bc", "bt", "btb"), ("S", "Sb")]:
        run(omit=cut)
