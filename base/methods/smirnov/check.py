"""Audit 38050 dates, sites and the Tenishevoy approach without media or network."""
import csv
import json
import math
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]


def read(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def main(paths):
    rows = {r['item']: r for r in read(HERE / 'prints.csv')}
    assert sorted(map(int, rows)) == list(range(1, 23))
    assert [int(rows[k]['museum_system_id']) for k in sorted(rows)] == list(range(68503, 68525))
    register = read(BASE / 'museum-index.csv')
    hotel = next(r for r in register if r['inventory'] == 'СМЗ КП 37179/19')
    city = {r['item']: r for r in register if r['series'] == '38050'}
    links = {r['url'] for r in read(BASE / 'pastvu.csv')}
    pins = {r['catalog_id']: r for r in read(BASE / 'documented.csv')}
    assert set(rows) - set(city) == {'11'} and '1980' in rows['11']['date_original']
    assert len(city) == 21 and sum(r['date_original'] == '1950-е гг.' for r in city.values()) == 17
    assert {k for k, r in city.items() if not r['lat']} == {'6', '12', '13'}
    assert 'relation/13528214' in city['20']['location_sources']
    assert city['20']['date_original'] == '1946 г.'
    assert pins[city['20']['catalog_id']]['location_class'] == 'C'
    for k, m in city.items():
        row = rows[k]
        for col, field in [('site', 'place'), ('url', 'url'), ('size_cm', 'dimensions_original'),
                           ('date_original', 'date_original'), ('title_original', 'title_original')]:
            assert row[col] == m[field], (k, col)
        assert set(row['compare_pastvu'].split()) <= links
        mapped = pins.get(m['catalog_id'])
        assert bool(mapped) == bool(m['lat']), k
        if not mapped:
            continue
        if k != '7':
            assert mapped['location_class'] == 'C' and not mapped['azimuth']
        if k in {'4', '5', '21', '22', '17', '19'}:
            assert row['compare_pastvu']
            pv = {'P' + url.split('/')[-1] for url in row['compare_pastvu'].split()}
            assert pv <= set(mapped['checked_pastvu'].split()), k
    assert sum(m['catalog_id'] in pins for m in city.values()) == 18
    for a, b in [('4', '5'), ('12', '13'), ('21', '22')]:
        assert rows[a]['title_original'] == rows[b]['title_original']
        assert rows[a]['size_cm'] != rows[b]['size_cm']
    square = city['7']
    camera = pins[square['catalog_id']]

    def angle(target):
        east = (float(target['lon']) - float(square['lon'])) * 64327.92596
        north = (float(target['lat']) - float(square['lat'])) * 111319.6577
        return math.degrees(math.atan2(east - int(camera['offset_east_m']),
                                       north - int(camera['offset_north_m']))) % 360

    assert round(angle(square)) == int(camera['azimuth']) == 323
    assert 20 < angle(hotel) - angle(square) < 25
    print('22 objects, 21 in period, 18 located. Square and hotel bearings',
          round(angle(square)), round(angle(hotel)))
    if paths:
        found = {}
        for path in paths:
            with open(path, encoding='utf-8-sig') as source:
                for line in source:
                    if '38050/' not in line:
                        continue
                    item = json.loads(line)
                    code = item.get('gikNumber') or ''
                    if code.startswith('СМЗ КП 38050/'):
                        k = code.split('/')[-1]
                        assert item['periodStr'] == rows[k]['date_original']
                        assert item['actNumber'] == '№ 207 от 04.10.2017'
                        assert str(item['extExhibitId']) == rows[k]['museum_system_id']
                        assert str(item['id']) == rows[k]['url'].split('=')[-1]
                        found[k] = item['startDate']
        assert set(found) == set(rows) and len(set(found.values())) == 1
        print('Verified accession, common startDate and individual periodStr for', len(found))


if __name__ == '__main__':
    main(sys.argv[1:])
