"""Audit the index offline. Optionally compare shelf marks with the local catalogue snapshot."""
import argparse
import csv
import gzip
import hashlib
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
PREFIX = 'ГНИМА ОФ-5755/'
DIGEST = '71be722c1a1cc62cbaece9820fd8fc073389be4d6ff1545496b0fa30511a5794'


def records(path):
    with path.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def snapshot(path, files):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    require(digest.hexdigest() == DIGEST, 'Wrong data_12.jsonl.gz release')
    selected = set()
    with gzip.open(path, 'rb') as stream:
        for line in stream:
            if b'5755' not in line:
                continue
            row = json.loads(line)
            shelf = row.get('gikNumber') or ''
            if not shelf.startswith(PREFIX):
                continue
            number = shelf[len(PREFIX):]
            target = files[number]
            require(number not in selected and row['museum']['id'] == 2732, shelf)
            require(len(row['images']) == 1, shelf)
            require(str(row['id']) == target['catalog_id'] and str(row['regNumber']) == target['register_id'], shelf)
            require(row['periodStr'] == target['date_original'], shelf)
            require(' '.join(row['name'].split()) == target['title_original'], shelf)
            selected.add(number)
    require(selected == files.keys(), 'Snapshot selection differs from the index')
    print('Snapshot, shelf marks, titles, dates and registration numbers verified')


def check():
    raw = records(HERE / 'files.csv')
    files = {r['file']: r for r in raw}
    require(len(raw) == len(files) == len({r['catalog_id'] for r in raw}) == 111, 'File count')
    for i in range(1, 112):
        f = files[str(i)]
        require(f['shelfmark'] == PREFIX + str(i), str(i))
        require(f['url'] == 'https://goskatalog.ru/portal/#/collections?id=' + f['catalog_id'], str(i))
        require((f['disposition'] == 'other city') == (i >= 100), str(i))

    archive = {r['id']: r for r in records(BASE / 'archival-scenes.csv') if r['id'].startswith('ARC-MUAR-5755-')}
    atlas = {r['id']: r for r in records(BASE / 'atlas.csv') if r['id'] in archive}
    require(atlas.keys() == archive.keys(), 'Missing archive groups on the map')
    seen, groups, totals = set(), defaultdict(list), Counter()
    for entry in records(HERE / 'leaves.csv'):
        f = files[entry['file']]
        n = int(entry['leaf']) if entry['leaf'] else None
        pair = (int(f['file']), n)
        require(pair not in seen and entry['url'] == f['url'], pair)
        require(entry['subject'] and entry['status'] in {'exclude', 'hold', 'key', 'mapped'}, pair)
        seen.add(pair)
        totals[entry['status'], n is not None] += 1
        key = entry['map_id']
        require(bool(key) == (entry['status'] == 'mapped'), pair)
        if key:
            r = archive[key]
            require(r['url'] == f['url'] and r['locator'].startswith(f['shelfmark'] + ' · '), key)
            require(f['date_original'] in r['date_original'] and atlas[key]['origin'] == 'documented', key)
            groups[key].append(n)
    require(archive.keys() == groups.keys(), 'Unindexed archive range')
    for key, nums in groups.items():
        tail = archive[key]['locator'].split(' · ')[-1]
        if nums == [None]:
            require(tail == 'без нумерации в описи', key)
            continue
        limits = [int(x) for x in re.findall(r'\d+', tail)]
        require(nums == list(range(limits[0], limits[-1] + 1)), key)
    require(totals['mapped', True] == 218 and totals['mapped', False] == 2, totals)
    require(sum(file_no == 32 for file_no, _ in seen) == 69, 'Leaves 88 to 156')
    for n in (2, 3):
        camera = archive['ARC-MUAR-5755-82-0' + str(n)]
        tower = archive['ARC-MUAR-5755-82-01']
        x = (float(tower['lon']) - float(camera['lon'])) * math.cos(math.radians(float(tower['lat'])))
        y = float(tower['lat']) - float(camera['lat'])
        direction = math.degrees(math.atan2(x, y)) % 360
        require(abs(direction - int(camera['azimuth'])) < 2 and camera['location_class'] == 'B', n)
        print(f'File 82 leaf {n} · {direction:.1f}° from the selected point to the belfry')
    print(f'{len(files)} files · {len(seen)} index rows · {len(groups)} mapped archive groups')
    print(f"{totals['mapped', True]} numbered leaves with mapped subjects · {totals['mapped', False]} unnumbered runs")
    return files


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--snapshot', type=Path, help='Local path to the metadata file data_12.jsonl.gz')
    args = parser.parse_args()
    index = check()
    if args.snapshot:
        snapshot(args.snapshot, index)
