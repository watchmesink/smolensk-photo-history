"""Audit the September 1952 survey, source claims, placements and bearings offline."""
from collections import Counter
import csv
from math import atan2, degrees
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]


def rows(path):
    with path.open(newline='', encoding='utf-8-sig') as file:
        return list(csv.DictReader(file))


def main():
    museum = {r['item']: r for r in rows(BASE/'museum-index.csv') if r['series'] == '5661'}
    records = rows(HERE/'inventory.csv')
    refs = rows(HERE/'pastvu.csv')
    assert [int(r['item']) for r in records] == list(range(173, 262))
    assert len({r['museum_system_id'] for r in records}) == 89
    by_id = {r['cid']: r for r in rows(BASE/'pastvu.csv')}
    published = {r['cid']: r for r in refs}
    assert len(refs) == len(published) == 32
    assert {r['cid'] for r in refs if not r['item']} == {'536318'}
    atlas = {r['catalog_id']: r for r in rows(BASE/'documented.csv')}
    counts, dates, credits = Counter(), Counter(), Counter()
    for r in records:
        i = r['item']
        item = museum[i]
        day = r['day']
        assert r['catalog_id'] == item['catalog_id']
        assert r['print_cm'] == item['dimensions_original']
        assert item['date_original'] == day + ' сентября 1952 г.'
        assert 'Каверзнев' in item['author_original']
        assert bool(item['lat'] and item['lon']) == (i != '179')
        assert set(r['test_pastvu'].split()) <= set(by_id)
        counts[r['role']] += 1
        dates[day] += 1
        p = r['direct_citation']
        assert item['cited_by_pastvu'] == (by_id[p]['url'] if p else '')
        if p:
            claim = published[p]
            assert claim['item'] == i and claim['catalog_id'] == item['catalog_id']
            assert claim['source'] == item['url'] and claim['date'] == '1952-09-' + day
            assert p in r['test_pastvu'].split()
            assert r['role'] == ('citation-disputed' if i == '229' else 'cited')
            assert r['atlas_id'] == 'P' + p
            credits[day] += 1
        if r['role'] == 'documented':
            d = atlas[r['catalog_id']]
            assert r['atlas_id'] == 'GK' + item['catalog_id']
            assert not p and d['year_from'] == d['year_to'] == '1952'
            if d['azimuth']:
                h = degrees(atan2(-int(d['offset_east_m']), -int(d['offset_north_m']))) % 360
                assert abs((h - int(d['azimuth']) + 180) % 360 - 180) < 1
                print('Toward site', i, round(h, 1), 'degrees')
        elif not p:
            assert not r['atlas_id']
    assert counts == {'cited': 30, 'citation-disputed': 1, 'documented': 12,
                      'site-unknown': 1, 'pending': 45}
    for day in sorted(dates):
        print('September', day, 'prints', dates[day], 'credits', credits[day])
    print(counts)


if __name__ == '__main__':
    main()
