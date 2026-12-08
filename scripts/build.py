#!/usr/bin/env python3
"""Validate grants.json and inline it into index.html (the live directory reads the inlined copy).

Usage: python3 scripts/build.py   (run from anywhere)
"""
import json, re, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, PAGE, EVENTS = ROOT / 'grants.json', ROOT / 'index.html', ROOT / 'content' / 'events.json'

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
        if g.get('women') not in (None, True, False): errs.append(f'{t}: women must be true or false')
        if g.get('amountShort') is not None and not (isinstance(g['amountShort'], str) and 0 < len(g['amountShort']) <= 28): errs.append(f'{t}: amountShort must be 1-28 characters')
        if g.get('change') and not g.get('changedOn'): errs.append(f'{t}: change needs changedOn')
        for k in ('date', 'lastChecked', 'added', 'changedOn'):
            v = g.get(k)
            if v:
                try: datetime.date.fromisoformat(v)
                except ValueError: errs.append(f'{t}: {k} not ISO date')
    return errs


def validate_events(evs):
    """content/events.json is read by the page at runtime; this only checks it."""
    errs = []
    if not isinstance(evs, list): return ['events.json: must be a list']
    for i, e in enumerate(evs):
        t = e.get('title', f'event #{i}') if isinstance(e, dict) else f'event #{i}'
        if not isinstance(e, dict): errs.append(f'{t}: must be an object'); continue
        for k in ('title', 'date', 'link'):
            if not e.get(k): errs.append(f'{t}: missing {k}')
        try: datetime.date.fromisoformat(e.get('date', ''))
        except ValueError: errs.append(f'{t}: date not ISO (YYYY-MM-DD)')
        if not str(e.get('link', '')).startswith('https://'): errs.append(f'{t}: link not https')
        if e.get('image') and not str(e['image']).startswith(('https://', 'assets/')): errs.append(f'{t}: image must be https or assets/')
        if not isinstance(e.get('tags', []), list): errs.append(f'{t}: tags must be a list')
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
    evs = json.loads(EVENTS.read_text()) if EVENTS.exists() else []
    errs += validate_events(evs)
    if errs:
        print('\n'.join(errs)); sys.exit(1)
    inline(d)
    v = sum(1 for g in d if g['checked'])
    up = sum(1 for e in evs if e['date'] >= datetime.date.today().isoformat())
    print(f'Events: {len(evs)} listed, {up} upcoming.')
    print(f'OK: {len(d)} entries ({v} verified, {len(d) - v} from research sheet). {len(DATA.read_bytes()) // 1024} KB of data.')
