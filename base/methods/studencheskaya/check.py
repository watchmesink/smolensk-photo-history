"""Identify the cathedral and compare two western sight lines. Standard library only."""
from math import cos, radians, sin, sqrt

# East and north in metres at 54.79 N, 32.05 E. The base is the NW end of
# the western front. Keep the high dome, side crosses and tower separate.
def site(u, v):
    a = radians(37.5)
    return 263 + cos(a)*u - sin(a)*v, -150 + sin(a)*u + cos(a)*v


control = {
    'D': site(42.7, 12.3), 'H': site(30.8, 0), 'F': site(18.9, -12.3),
    'A': site(41.8, 19.85), 'C': site(0, -19.65),
    'G': (237.3, -144.9), 'U': (241.5, -180.)
}
# x readings only. Prints scaled to 600 px width.
views = {
    'A0768': ((-260, -18), 102, dict(D=258,H=278,F=299,A=251,C=323,G=307,U=352)),
    'A1040': ((-508, -56), 102, dict(D=231,H=243,F=256,A=225,C=271,G=258,U=289)),
    'A0935': ((-236, -28), 96, dict(D=359,H=377,F=399,A=350,C=421,G=408,U=449)),
    'P308174': ((-255, 7), 103, dict(D=315,H=356,F=405,A=299,C=463,G=425))
}


def projection(camera, axis, marks, drop=()):
    x, y = camera
    a = radians(axis)
    values = {}
    for key in marks:
        u, v = control[key]
        dx, dy = u-x, v-y
        depth = dx*sin(a) + dy*cos(a)
        if depth <= 0:
            raise ValueError('Behind the camera')
        values[key] = (dx*cos(a) - dy*sin(a)) / depth
    keep = [k for k in marks if k not in drop]
    m = sum(values[k] for k in keep) / len(keep)
    n = sum(marks[k] for k in keep) / len(keep)
    f = sum((values[k]-m)*(marks[k]-n) for k in keep) / sum((values[k]-m)**2 for k in keep)
    residuals = {k: round(n + f*(v-m) - marks[k], 2) for k, v in values.items()}
    rms = sqrt(sum(residuals[k]**2 for k in keep) / len(keep))
    return round(f), round(rms, 1), residuals


if __name__ == '__main__':
    for name, (camera, axis, marks) in views.items():
        print(name, 'focal and RMS in pixels, residuals by control')
        print('nominal', projection(camera, axis, marks))
        print('omit both towers', projection(camera, axis, marks, ('U', 'G')))
        for step in (-150, 150):
            x, y = camera
            print('change easting', step, projection((x+step, y), axis, marks)[:2])
