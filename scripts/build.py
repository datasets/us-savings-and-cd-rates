#!/usr/bin/env python3
"""US average rates on savings accounts and certificates of deposit, monthly since April 2021, from the FDIC's
"National Rates and Rate Caps" pages. Standard library only.

python3 scripts/build.py            keep what is published, read the three newest pages, build data/
python3 scripts/build.py --all      read every page since April 2021 again and rewrite archive/tables.json
python3 scripts/build.py --offline  rebuild from archive/ (as retrieved on 26 December 2026; later months are only in data/)
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
"""
import csv, datetime, html, json, re, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://www.fdic.gov'
LIST = SITE + '/national-rates-and-rate-caps/national-rates-and-rate-caps-previous-rates'
ARCHIVE, OUT = ROOT / 'archive' / 'tables.json', ROOT / 'data' / 'monthly.csv'
PRODUCTS = ['Savings', 'Interest Checking', 'Money Market', '1 month CD', '3 month CD', '6 month CD', '12 month CD', '24 month CD', '36 month CD', '48 month CD', '60 month CD']
DEPOSIT = {'savings_pct': 'Savings', 'interest_checking_pct': 'Interest Checking', 'money_market_pct': 'Money Market', **{f'cd_{m}_month_pct': f'{m} month CD' for m in (1, 3, 6, 12, 24, 36, 48, 60)}}
MARKET = {'fed_funds_rate_pct': 'Savings', **{f'treasury_{m}_month_pct': f'{m} month CD' for m in (1, 3, 6, 12, 24, 36, 60)}}
def fetch(url):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'DataHub (+https://datahub.io)'}), timeout=120).read().decode('utf-8', 'replace')
        except OSError:
            if i == 4: raise
            time.sleep(15 * (i + 1))
text = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
def pages():   # date published -> address, from the FDIC's list
    found = {datetime.datetime.strptime(d, '%B %d, %Y').date().isoformat(): u for u, d in re.findall(r'href="([^"]+)"[^>]*>\s*([A-Z][a-z]+ \d{1,2}, 20\d\d)\s*<', fetch(LIST))}
    return {d: u if u.startswith('http') else SITE + u for d, u in sorted(found.items()) if d >= '2021-04-01' and ('/national-rates' in u)}
def read(url, day):   # {product: [national rate, market yield]} as printed
    page = fetch(url); said = re.search(r'Rate Cap Information as of ([A-Z][a-z]+ \d{1,2}, 20\d\d)', text(page))
    assert said and datetime.datetime.strptime(said[1], '%B %d, %Y').date().isoformat() == day, ('page is not the one listed', url, day, said and said[0])
    tables = [t for t in re.findall(r'(?s)<table.*?</table>', page) if 'National Deposit Rates' in text(t)]; assert len(tables) == 1, ('table missing', url)
    rows = [[text(c) for c in re.findall(r'(?s)<t[hd].*?</t[hd]>', r)] for r in re.findall(r'(?s)<tr.*?</tr>', tables[0])]
    head = rows[0]; assert head[0].startswith('Deposit Products') and re.fullmatch(r'National Deposit Rates 2', head[1]) and re.fullmatch(r'Treasury Yield 3', head[3]), ('columns changed', url, head)
    got = {r[0]: r for r in rows[1:]}; assert list(got) == PRODUCTS, ('products changed', url, list(got))
    out = {}
    for p, r in got.items():
        n, y, cap = r[1], r[3], r[2]
        if p == '48 month CD': y = ''   # the FDIC repeats the 36-month yield here, with a footnote mark
        assert re.fullmatch(r'\d+\.\d\d', n) and (p == '48 month CD' or re.fullmatch(r'\d+\.\d\d', y)), ('blank or text', url, r)
        assert abs(float(cap) - float(n) - .75) < .011, ('the FDIC cap is not the rate plus 0.75: columns mixed up?', url, r)
        out[p] = [n, y]
    assert out['Savings'][1] == out['Interest Checking'][1] == out['Money Market'][1], ('the federal funds rate differs between rows', url)
    return out
tables = json.loads(ARCHIVE.read_text()) if ARCHIVE.exists() else {}
row = lambda d, t: {'published': d, **{c: t[p][0] for c, p in DEPOSIT.items()}, **{c: t[p][1] for c, p in MARKET.items()}}
rows = {d: row(d, t) for d, t in tables.items()}
if '--offline' not in sys.argv:
    if OUT.exists() and '--all' not in sys.argv: rows.update({r['published']: r for r in csv.DictReader(open(OUT))})
    listed = pages(); assert len(listed) >= 70, ('list of pages is short', len(listed))
    want = list(listed) if '--all' in sys.argv else sorted({d for d in listed if d not in rows} | set(list(listed)[-3:]))
    for d in want: t = read(listed[d], d); rows[d] = row(d, t); tables[d] = t; time.sleep(1)
    if '--all' in sys.argv: ARCHIVE.write_text(json.dumps(dict(sorted(tables.items())), indent=0) + '\n')
    assert set(listed) <= set(rows)
    assert (datetime.date.today() - datetime.date.fromisoformat(max(rows))).days <= 75, ('source has stopped', max(rows))
out = [rows[d] for d in sorted(rows)]; months = [r['published'][:7] for r in out]
want = ['2021-04'] + [f'{y}-{m:02d}' for y in range(2021, 2100) for m in range(1, 13) if '2021-04' <= f'{y}-{m:02d}' <= months[-1]]
assert len(out) >= 70 and months == want, ('a month missing or twice', [m for m in want if m not in months])   # April 2021 has two pages
for r in out:
    for c in DEPOSIT: assert 0 < float(r[c]) < 12, ('implausible', r['published'], c, r[c])
    for c in MARKET: assert 0 <= float(r[c]) < 15, ('implausible', r['published'], c, r[c])
with open(OUT, 'w', newline='') as h:
    w = csv.DictWriter(h, list(out[0]), lineterminator='\n'); w.writeheader(); w.writerows(out)
print(len(out), 'months to', out[-1])
