#!/usr/bin/env python3
"""Write a monthly "Unlock in numbers" report from GoatCounter.

Usage: python3 scripts/report.py [YYYY-MM]     (default: last month)
Writes reports/YYYY-MM.md and prints it.

Needs read access to https://wdncollective.goatcounter.com/api/v0. In the cloud
environment the API key is saved as a network secret and the proxy adds it to the
request, so no key appears here. Locally, set GOATCOUNTER_TOKEN.
Everything here is aggregate counts: GoatCounter stores no personal data.
"""
import datetime, json, os, sys, urllib.parse, urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = os.environ.get('GOATCOUNTER_API', 'https://wdncollective.goatcounter.com/api/v0')
TOKEN = os.environ.get('GOATCOUNTER_TOKEN', 'proxy-injects-this')


def get(path, **params):
    url = f'{API}/{path}?' + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={'Authorization': f'Bearer {TOKEN}', 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def all_hits(start, end):
    out, after = [], None
    for _ in range(20):
        params = dict(start=start, end=end, limit=200)
        if after: params['exclude_paths'] = after
        d = get('stats/hits', **params)
        out += d.get('hits', [])
        if not d.get('more'): break
        after = ','.join(str(h['path_id']) for h in out if 'path_id' in h)
    return out


def month_range(ym):
    y, m = map(int, ym.split('-'))
    start = datetime.date(y, m, 1)
    end = (start.replace(day=28) + datetime.timedelta(days=4)).replace(day=1) - datetime.timedelta(days=1)
    return start.isoformat(), end.isoformat()


def build(ym, total, hits, refs, locs, grants):
    names = {g_id: t for g_id, t in grants}
    pages = [h for h in hits if not h.get('event')]
    ev = {h['path'].removeprefix('event/').strip('/'): h['count'] for h in hits if h.get('event') or h['path'].startswith('event/')}
    group = defaultdict(dict)
    for k, v in ev.items():
        head, _, tail = k.partition('/')
        group[head][tail or head] = v

    def top(d, n=8):
        return sorted(d.items(), key=lambda x: -x[1])[:n]

    def pct(d, key):
        t = sum(d.values()); return f'{round(100 * d.get(key, 0) / t)}%' if t else 'n/a'

    visitors = total.get('total', 0)
    funder = ev.get('funder-click', 0)
    listings = sorted((h for h in pages if h['path'].startswith('/grant/')), key=lambda h: -h['count'])[:10]
    L = [f'# Unlock in numbers: {datetime.date.fromisoformat(ym + "-01"):%B %Y}', '',
         '_Aggregate counts from GoatCounter (cookieless, no personal data). Visitors are unique visitors per day, summed._', '',
         '## Headlines', '',
         f'- **{visitors:,}** visitors',
         f'- **{funder:,}** click-throughs to funders',
         f'- **{ev.get("eligibility-checked", 0):,}** eligibility checks',
         f'- **{ev.get("save", 0):,}** opportunities saved',
         f'- **{ev.get("share-listing", 0) + ev.get("share-saved", 0):,}** shares (listings and saved lists)',
         f'- **{ev.get("instagram", 0):,}** clicks to Instagram, **{ev.get("ticket-click", 0):,}** to events, **{ev.get("agency-click", 0):,}** to the agency, **{ev.get("partner-enquiry", 0):,}** partner enquiries', '']
    p = group.get('pulse', {})
    if sum(v for k, v in p.items() if k != 'dismissed'):
        answered = {k: v for k, v in p.items() if k != 'dismissed'}
        L += ['## Did Unlock help?', '', f'Of {sum(answered.values())} people who answered: **{pct(answered, "yes")} yes**, {pct(answered, "notyet")} not yet, {pct(answered, "no")} no.', '']
    if group.get('profile'):
        L += ['## Who used it (from optional eligibility answers)', ''] + [f'- {k.replace("-", " ")}: {pct(group["profile"], k)}' for k, _ in top(group['profile'])] + ['']
        if group.get('profile-where'): L += [f'- London-based: {pct(group["profile-where"], "london")}', '']
    if group.get('funder-reach'):
        L += ['## Where the money is', '', f'- {pct(group["funder-reach"], "london")} of funder click-throughs were London funds']
        if group.get('funder-area'): L += ['- Top areas: ' + ', '.join(f'{k.replace("-", " ")} ({v})' for k, v in top(group['funder-area'], 5))]
        L += ['']
    if listings:
        L += ['## Most viewed opportunities', ''] + [f'{i}. {names.get(h["path"][7:], h.get("title") or h["path"])} ({h["count"]})' for i, h in enumerate(listings, 1)] + ['']
    if group.get('search'):
        L += ['## What people searched for', '', ', '.join(f'"{k.replace("-", " ")}" ({v})' for k, v in top(group['search'], 12)), '']
    if refs:
        L += ['## Where visitors came from', ''] + [f'- {r.get("name") or "Direct / unknown"}: {r.get("count", 0)}' for r in refs[:10]] + ['']
    if locs:
        L += ['## Locations', ''] + [f'- {r.get("name") or r.get("id")}: {r.get("count", 0)}' for r in locs[:8]] + ['']
    L += ['## For PR', '', f'"In {datetime.date.fromisoformat(ym + "-01"):%B}, {visitors:,} people used What Does Not® Unlock, clicking through to funders {funder:,} times."', '',
          'Check figures against the GoatCounter dashboard before publishing. Click-throughs are visits to funders, not applications or awards.']
    return '\n'.join(L) + '\n'


if __name__ == '__main__':
    today = datetime.date.today()
    ym = sys.argv[1] if len(sys.argv) > 1 else (today.replace(day=1) - datetime.timedelta(days=1)).strftime('%Y-%m')
    start, end = month_range(ym)
    data = json.loads((ROOT / 'grants.json').read_text())
    import re, unicodedata
    gid = lambda t: re.sub(r'^-|-$', '', re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', t.lower())))
    grants = [(gid(g['title']), g['title']) for g in data]
    total = get('stats/total', start=start, end=end)
    hits = all_hits(start, end)
    try: refs = get('stats/toprefs', start=start, end=end).get('stats', [])
    except Exception: refs = []
    try: locs = get('stats/locations', start=start, end=end).get('stats', [])
    except Exception: locs = []
    md = build(ym, total, hits, refs, locs, grants)
    out = ROOT / 'reports' / f'{ym}.md'
    out.parent.mkdir(exist_ok=True)
    out.write_text(md)
    print(md)
