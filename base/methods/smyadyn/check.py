"""Check the Smyadyn positions and publication pairs with the Python standard library."""
from collections import defaultdict
import csv
from pathlib import Path
from math import hypot, sin, cos, radians, atan2, degrees

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
CX = 32.007617
CY = 54.790082

def local(y, x):
    return ((float(x) - CX)*64327.92596, (float(y) - CY)*111319.6577)

def offset(point, angle=74):
    # Positive axes point toward the sanctuary and across to church south.
    u, v = point
    a = radians(angle)
    return u*sin(a)+v*cos(a), u*cos(a)-v*sin(a)

def delta(cam, target):
    return (target[0] - cam[0], target[1] - cam[1])

def azimuth(a, b):
    return degrees(atan2(*delta(a, b))) % 360

def diff(x, y):
    return (x-y+180) % 360 - 180

def ray_grid(pv):
    rays = []
    for key in ('307600','367377','367378','367380'):
        r = pv[key]
        rays.append((key,local(r['lat'], r['lon']), {'E':90, 'NE':45, 'SW':225}[r['direction']]))
    def mismatch(q, rays):
        return [diff(azimuth(o, q), a) for k, o, a in rays]
    candidates = [(x,y) for x in range(-90,31) for y in range(-60,31)]
    for omitted in ('', *(i[0] for i in rays)):
        sample = [r for r in rays if r[0] != omitted]
        feasible = [q for q in candidates if max(map(abs, mismatch(q, sample))) <= 22.5]

        band = [hypot(*q) for q in feasible]
        print('Drop', omitted or 'none', len(band), 'points', round(min(band), 1), 'to', round(max(band), 1), 'm')
        if not omitted:
            print('Listing errors in degrees', [(r[0], round(d, 1)) for r, d in zip(rays, mismatch((0, 0), rays))])
            print('Best minimax fit', min((max(map(abs, mismatch(q, rays))), q) for q in candidates))
            assert len(band) == 98 and 31 < min(band) < 32 and 47 < max(band) < 48
        if omitted == '367380':
            assert (0, 0) in feasible

def rms(points):
    # Fit x and y independently to allow anisotropic print scaling.
    error = 0
    for axis in (0, 1):
        p = [a[axis] for a in points]
        q = [a[axis+2] for a in points]
        x = sum(p)/len(p)
        y = sum(q)/len(q)
        scale = sum((u-x)*(v-y) for u, v in zip(p, q)) / sum((u-x)**2 for u in p)
        assert scale > 0
        error += sum((y + scale*(u-x) - v)**2 for u, v in zip(p, q))
    return (error / len(points))**0.5


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def main():
    pv = {r['cid']: r for r in rows(BASE/'pastvu.csv')}
    photos = {r['id']: r for r in rows(BASE/'photos.csv')}
    editions = {(r['photo_id'], r['publication_id']) for r in rows(BASE/'publications.csv')}
    print('St Basil at', local(54.791125, 32.006700), 'm, distance', round(hypot(*local(54.791125, 32.006700)), 1))
    ray_grid(pv)
    for key, station, target, az in [
        ('O861043288088', (-16.5, -12), (-14.5, 0), 155),
        ('O861055849752', (-3, 4), (-7, 4), 270)
    ]:
        r = photos[key]
        pin = local(r['lat'], r['lon'])
        moved = hypot(*delta(offset(station), offset(station, 68)))
        print(key, 'relative station', pin, 'axis model', round(azimuth(offset(station), offset(target)), 1),
              'catalog', az, 'rotation shift', round(moved, 2), 'm')
        assert hypot(*delta(offset(station), pin)) < 1 and int(r['azimuth']) == az
        assert r['location_class'] == 'B' and r['radius_band_m'] == '100'
    pairs = defaultdict(list)
    for r in rows(HERE/'ties.csv'):
        p = tuple(float(r[k]) for k in ('x1', 'y1', 'x2', 'y2'))
        assert 0 <= p[0] < 560 and 0 <= p[2] < 560
        assert 0 <= p[1] < int(r['height_1']) and 0 <= p[3] < int(r['height_2'])
        pairs[r['first'], r['second']].append(p)
    assert len(pairs) == 9
    for (a, b), points in pairs.items():
        assert len(set(points)) == 16
        error = rms(points)
        print(a, b, round(error, 3), 'px')
        if (a, b) == ('C77126800', 'P367374'):
            assert '367374' in pv and a not in photos and error < 1
        else:
            assert (a, b) in editions and photos[a]['year_from'] == '1908' and error < 0.2
    expected = {('5073', str(i)) for i in range(40, 53)} | {('94', '1816'), ('94', '1817')}
    museum = {(r['series'], r['item']): r for r in rows(BASE/'museum-index.csv')}
    for k in sorted(expected):
        r = museum[k]
        assert r['issue'] == '18' and r['lat'] and r['lon']
        print(r['inventory'], r['catalog_id'], r['topic'])


if __name__ == '__main__':
    main()
