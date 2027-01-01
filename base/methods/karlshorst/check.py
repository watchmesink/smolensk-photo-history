"""Refit point correspondences locally using only the CSV tables."""
import csv
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def fit(pairs, reflected):
    # A direct similarity is a complex scale (rotation and zoom) plus translation.
    # Conjugation also reverses handedness. A translation absorbs the flip axis.
    data = [(x.conjugate() if reflected else x, y) for x, y in pairs]
    a = sum(x for x, _ in data) / len(data)
    b = sum(y for _, y in data) / len(data)
    factor = sum((x-a).conjugate() * (y-b) for x, y in data) / sum(abs(x-a)**2 for x, _ in data)
    return lambda x: factor * ((x.conjugate() if reflected else x) - a) + b


def check():
    register = read('register.csv')
    links = {r['map_id']: r for r in register if r['map_id']}
    atlas = {r['id']: r for r in read('../../atlas.csv')}
    require(len(register) == len({r['berlin_id'] for r in register}) == 54, 'Selection')
    require(sum(int(r['in_place_index']) for r in register) == 31, 'Place query')
    require(len(links) == 22 and links.keys() <= atlas.keys(), 'Map links')
    for r in register:
        require(bool(r['map_id']) == (r['review'] == 'linked'), r)
        require(r['url'] == 'https://berlin.museum-digital.de/object/' + r['berlin_id'], r)
        if r['national_id']:
            require(r['national_url'] == 'https://nat.museum-digital.de/object/' + r['national_id'][1:], r)
        if r['link_basis'] == 'same accession':
            require(atlas[r['map_id']]['url'] == r['national_url'], r)
    print(Counter(r['review'] for r in register))
    matches = defaultdict(list)
    for row in read('ties.csv'):
        matches[row['source'], row['target']].append(row)
    expected = {(r['national_id'], target) for target, r in links.items() if 'geometry' in r['link_basis']}
    expected.add(('K935264', 'A1192'))
    require(matches.keys() == expected, 'Unexpected pairs')
    for g in read('geometry.csv'):
        key = (g['source'], g['target'])
        rows = matches.pop(key)
        require(len(rows) == int(g['mutual']), key)
        require(len({r['i'] for r in rows}) == len({r['j'] for r in rows}) == len(rows), key)
        pairs = []
        for r in rows:
            x, y = complex(float(r['ax']), float(r['ay'])), complex(float(r['bx']), float(r['by']))
            for p, side in ((x, 'a'), (y, 'b')):
                require(0 <= p.real < int(g['width_'+side]) and 0 <= p.imag < int(g['height_'+side]), key)
            if r['inlier'] == '1':
                pairs.append((x, y))
        require(len(pairs) == int(g['inliers']) and len(pairs) >= 30, key)
        flip = g['reflected'] == '1'
        def residual(reverse):
            fit_point = fit(pairs, reverse)
            return (sum(abs(fit_point(x)-y)**2 for x, y in pairs) / len(pairs)) ** 0.5
        rmse, opposite = residual(flip), residual(not flip)
        require(rmse < 1.5 and opposite > 5 * rmse, key)
        # Refit on alternating points. The held subset is selected by the original fit too.
        f = fit(pairs[::2], flip)
        error = median(abs(f(x)-y) for x, y in pairs[1::2])
        require(error < 1.5, key)
        print(*key, 'reflected' if flip else 'direct', len(pairs),
              f'RMSE {rmse:.2f} px, opposite {opposite:.2f} px, split median {error:.2f} px')
    require(not matches, 'Missing geometry')
    print('22 existing map groups, 16 print pairs and 1 boundary check verified')


if __name__ == '__main__':
    check()
