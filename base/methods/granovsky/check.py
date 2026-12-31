"""Cross-check Granovsky prints, postcards and PastVu credits. No media or network.
Optional arguments are uncompressed public State Catalog JSONL files.
"""
from collections import Counter
import csv
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def main(paths):
    museum = {(r['series'], r['item']): r for r in read(BASE/'museum-index.csv')}
    pv = {r['cid']: r for r in read(BASE/'pastvu.csv')}
    pins = {r['catalog_id'] for r in read(BASE/'documented.csv')}
    printed = read(HERE/'prints.csv')
    cards = read(HERE/'postcards.csv')
    credits = read(HERE/'pastvu.csv')
    assert [int(r['photo_register']) for r in printed] == list(range(5042, 5116))
    assert sum(bool(r['library_url']) for r in cards) == 14
    assert {r['item'] for r in cards if r['size_cm'] == '14,5х10,5'} == {'35', '36'}
    assert len(credits) == len({r['cid'] for r in credits}) == 19
    assert {r['cid'] for r in credits if r['direct_14533']} == {'787951'}
    by_id = {}
    for batch, series, year, first, last in [(printed, '14533', '1963', 1, 74),
                                           (cards, '30089', '1965', 33, 47)]:
        assert [int(r['item']) for r in batch] == list(range(first, last+1))
        for r in batch:
            k = r['item']
            item = museum[series, k]
            assert item['url'] == r['source'] and item['dimensions_original'] == r['size_cm']
            assert item['date_original'] == year + ' г.'
            by_id[item['catalog_id']] = (series, r)
            if series == '14533':
                assert int(re.search(r'\d+', item['inventory_code'])[0]) == int(r['photo_register'])
                assert (r['role'] == 'documented') == (item['catalog_id'] in pins)
                assert bool(item['lat']) == (r['role'] in {'documented', 'comparison', 'cited'})
                if k == '41':
                    assert item['cited_by_pastvu'] == pv['787951']['url']
            else:
                for n in r['compare_14533'].split():
                    assert k in printed[int(n)-1]['compare_30089'].split()
    for r in credits:
        assert r['url'] == pv[r['cid']]['url']
        for k in r['compare_30089'].split():
            assert r['cid'] in cards[int(k)-33]['compare_pastvu'].split()
    print('1963', Counter(r['role'] for r in printed))
    print('1965', len(cards), 'postcards, library links', sum(bool(r['library_url']) for r in cards))
    print('PastVu credits including tentative', len(credits))
    if paths:
        found = set()
        for path in paths:
            with open(path, encoding='utf-8-sig') as f:
                for line in f:
                    if '14533/' not in line and '30089/' not in line:
                        continue
                    item = json.loads(line)
                    key = str(item['id'])
                    if key not in by_id:
                        continue
                    series, r = by_id[key]
                    assert str(item['extExhibitId']) == r['museum_system_id']
                    if series == '14533':
                        assert item['obtainingSource'] == 'Грановский Н.' and item['gikDate'] == '1963-10-01'
                    else:
                        assert 'Ефременкова' in item['obtainingSource'] and item['gikDate'] == '1998-01-13'
                        assert item['actNumber'] == '№ 123 от 25.12.1997'
                    found.add(key)
        assert found == set(by_id), sorted(set(by_id)-found)
        print('Acquisition and object identifiers', len(found))


if __name__ == '__main__':
    main(sys.argv[1:])
