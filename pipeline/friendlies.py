import re, html, collections
from datetime import date
VVVRE = r"(?:FC VVV|VVV-Venlo|VVV)(?: \([^)]*\))?"
def parse_site():
    out, issues = [], []
    for line in open('fr_site.txt', encoding='utf-8').read().splitlines():
        if '¦' not in line: continue
        s, rest = line.split('¦', 1)
        y1 = int(s[:4]); note_ctx = ''
        for it in rest.split(' ;; '):
            it = html.unescape(it).replace('\xa0', ' ').strip()
            if not it: continue
            if it.startswith('meeste') or re.match(r'^[\w ,.\'-]+ \d+$', it) and not re.match(r'^\d', it):
                continue
            if it == 'internationale zomercompetitie': note_ctx = 'Internationale zomercompetitie (Intertoto)'; continue
            m = re.match(r'^(\d{1,2})-(\d{1,2})-(\d{4}) (.+?) (\d+)-(\d+)(?: \((.*?)\))?(?: \d+-\d+)?$', it)
            if not m: issues.append((s, it)); continue
            d, mo, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
            note = (m.group(7) or '')
            if not (date(y1, 6, 1) <= date(y, mo, d) <= date(y1 + 1, 7, 31)):
                if y in (y1 + 40, y1 + 41) or y == 1995 and y1 == 1954:  # typo like 1995 for 1955
                    note = (note + '; jaartal op site: ' + str(y)).strip('; '); y = y1 + 1 if mo < 7 else y1
            teams = m.group(4).replace('VVV- ', 'VVV - ')
            hm = re.match(r'^(' + VVVRE + r') - (.+)$', teams)
            am = re.match(r'^(.+) - (' + VVVRE + r')$', teams)
            if hm and am and re.search('VVV', am.group(1)):
                vh, opp = 1, hm.group(2)            # VVV vs VVV internal match
            elif hm: vh, opp = 1, hm.group(2)
            elif am: vh, opp = 0, am.group(1)
            else:
                mm = re.match(r'^(.+) - (MVV)$', teams)
                if mm and s == '1988-1989': vh, opp = 0, mm.group(1); note = (note + '; op site staat "' + teams + '"').strip('; ')
                else: issues.append((s, it)); continue
            gh, ga = int(m.group(5)), int(m.group(6))
            if note_ctx: note = (note_ctx + ('; ' + note if note else ''))
            out.append({'d': f'{y:04d}-{mo:02d}-{d:02d}', 's': s, 'h': vh, 'o': opp.strip(), 'n': teams,
                        'gf': gh if vh else ga, 'ga': ga if vh else gh, 'note': note, 'src': 'site'})
    return out, issues
def parse_wiki():
    out = []
    for line in open('fr_wiki.txt', encoding='utf-8').read().splitlines():
        d, h, a, sc, note = line.split('¦')
        y, mo = int(d[:4]), int(d[5:7]); s = f'{y}-{y+1}' if mo >= 7 else f'{y-1}-{y}'
        vh = 1 if 'VVV' in h else 0; gh, ga = map(int, sc.split('-'))
        out.append({'d': d, 's': s, 'h': vh, 'o': a if vh else h, 'n': f'{h} - {a}', 'gf': gh if vh else ga, 'ga': ga if vh else gh, 'note': note, 'src': 'WP'})
    return out
if __name__ == '__main__':
    a, iss = parse_site(); b = parse_wiki()
    print(len(a), len(b)); print('issues', iss)
    have = {x['d'] for x in a}
    print('wiki new', sum(1 for x in b if x['d'] not in have))
    print([x for x in a if x['note']][:8])
