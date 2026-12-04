#!/usr/bin/env python3
"""Validate grants.json and inline it into index.html (the live directory reads the inlined copy).

Usage: python3 scripts/build.py   (run from anywhere)
"""
import json, re, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, PAGE = ROOT / 'grants.json', ROOT / 'index.html'

STRUCTURES = {'charity', 'cio', 'cic_guarantee', 'cic_shares', 'ltd_nonprofit', 'ltd', 'sole_trader', 'individual', 'unincorporated'}
STATUSES = {'Open', 'Closing soon', 'Upcoming', 'Check dates', 'Invite only'}
KINDS = {'grant', 'programme', 'support', 'hub'}
FTYPES = {'grant', 'loan', 'prize', 'match', 'inkind', 'tax', 'programme', 'support', 'directory'}
REACH = {'UK', 'England', 'London', 'Borough', 'Other nations'}
REQUIRED = ['title', 'funder', 'amount', 'deadline', 'status', 'kind', 'fundingType', 'elig', 'structures', 'reach', 'area',
            'cat', 'desc', 'how', 'link', 'checked', 'effort', 'lastChecked', 'source']


def validate(d):
    errs, seen = [], set()
    for i, g in enumerate(d):
        t = g.get('title', f'#{i}')
        for k in REQUIRED:
            if k not in g or g[k] in (None, '') and k not in ('desc',):
                errs.append(f'{t}: missing {k}')
        if t in seen: errs.append(f'{t}: duplicate title')
        seen.add(t)
        if not str(g.get('link', '')).startswith('https://'): errs.append(f'{t}: link not https')
        if g.get('status') not in STATUSES: errs.append(f'{t}: bad status {g.get("status")}')
        if g.get('kind') not in KINDS: errs.append(f'{t}: bad kind')
        if g.get('fundingType') not in FTYPES: errs.append(f'{t}: bad fundingType')
        if g.get('reach') not in REACH: errs.append(f'{t}: bad reach')
        if not set(g.get('structures', [])) <= STRUCTURES: errs.append(f'{t}: bad structures {g.get("structures")}')
        if g.get('effort') not in (1, 2, 3): errs.append(f'{t}: effort must be 1-3')
        if g.get('openTrusting') not in (None, True): errs.append(f'{t}: openTrusting must be true or null')
        if g.get('gem') not in (None, True, False): errs.append(f'{t}: gem must be true or false')
        if g.get('change') and not g.get('changedOn'): errs.append(f'{t}: change needs changedOn')
        for k in ('date', 'lastChecked', 'added', 'changedOn'):
            v = g.get(k)
            if v:
                try: datetime.date.fromisoformat(v)
                except ValueError: errs.append(f'{t}: {k} not ISO date')
    return errs


def inline(d):
    s = PAGE.read_text()
    a = s.index('const grants = [')
    b = s.index('].map(g => ({', a)
    body = ',\n'.join(json.dumps(g, ensure_ascii=False).replace('<', '\\u003c') for g in d)
    PAGE.write_text(s[:a] + 'const grants = [\n' + body + '\n' + s[b:])


if __name__ == '__main__':
    d = json.loads(DATA.read_text())
    errs = validate(d)
    if errs:
        print('\n'.join(errs)); sys.exit(1)
    inline(d)
    v = sum(1 for g in d if g['checked'])
    print(f'OK: {len(d)} entries ({v} verified, {len(d) - v} from research sheet). {len(DATA.read_bytes()) // 1024} KB of data.')
