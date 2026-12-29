#!/usr/bin/env python3
"""Lijst van tegenstanders zonder logo → docs/LOGOS-ONTBREKEND.md (rol E, beeldbank).

Tabel 1 telt precies zoals build_stats.py (`dekking.logo.zonder_logo`): tegenstanders in officiële duels
(C, B, P, E) in het betaald voetbal, zonder logo in site/clublogos.json en zonder moederclub met logo
(Jong X / X 2). Tabel 2: alle andere tegenstanders zonder logo (amateurtijd, oefenduels, niet meegeteld,
type onbekend). Alleen lezen uit site/data.json en site/clublogos.json; geen netwerk.

    python3 pipeline/beelden/logos_ontbrekend.py
"""
import collections, json, os, re, sys

HIER = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HIER, '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'pipeline'))
from build_stats import OFFICIEEL, seizoen_van, tijdperk  # noqa: E402  zelfde regels als de telling in stats.json

SITE = os.path.join(ROOT, 'site')
UIT = os.path.join(ROOT, 'docs', 'LOGOS-ONTBREKEND.md')
# uitkomst van het opzoeken per club (stap 2): {club: tekst}; blijft bewaard, het script maakt de kolom niet leeg
GEVONDEN = os.path.join(HIER, 'logos_gevonden.json')
PIPE_LOGOS = os.path.join(ROOT, 'pipeline', 'clublogos.json')


def main():
    d = json.load(open(os.path.join(SITE, 'data.json'), encoding='utf-8'))
    logos = json.load(open(os.path.join(SITE, 'clublogos.json'), encoding='utf-8'))
    meta = d.get('clubs', {})
    gev = json.load(open(GEVONDEN, encoding='utf-8')) if os.path.exists(GEVONDEN) else {}
    gev = {k: v for k, v in gev.items() if not k.startswith('_')}
    def gevonden(c): return gev.get(c, '').replace('|', '/')

    def moederclub(club):  # gelijk aan build_stats.py
        kaal = club[5:] if club.startswith('Jong ') else club[:-2] if club.endswith(' 2') else None
        if not kaal: return None
        if kaal in logos: return kaal
        return next((k for k in logos if kaal in k or k in kaal), None)

    def heeft_logo(c): return bool(logos.get(c) or moederclub(c))

    M = d['matches']
    per_club = collections.defaultdict(list)
    for m in M: per_club[m['o']].append(m)

    def plaats(club, ms):
        g = re.search(r'\(([^()]+)\)\s*$', club)
        # alleen een plaatsnaam tussen haakjes, geen toevoeging als (comb.), (oud), (2e kl. am.), (HVV Helmond) of een land
        if g and re.match(r'[A-Z][a-zà-ÿ]', g.group(1)) and not re.search(r'\d|VV|\.|combinatie|^België$', g.group(1)):
            return g.group(1)
        uit = [m['plaats'] for m in ms if not m['h'] and m.get('plaats') and m['plaats'] != 'Venlo']
        return f'{uit[0]} (speelplaats uitduels)' if len(uit) >= 2 and len(set(uit)) == 1 else ''

    def status(club):
        r = meta.get(club)
        if not r: return ''
        t = {'b': 'bestaat', 'o': 'opgeheven/opgegaan', '?': 'onbekend'}.get(r[1], r[1])
        return f'{r[0]}; {t}' + (f' ({r[2]})' if len(r) > 2 and r[2] else '')

    def lijkt_op(club):
        # alleen een signaal: een logo-naam die met de clubnaam begint (MVV → MVV Maastricht); niet gecontroleerd
        if '(' in club: return ''          # naam met plaats of toevoeging: andere club dan de gelijknamige
        kaal = club
        return ', '.join(sorted(k for k in logos if k != kaal and (k.startswith(kaal + ' ') or k.startswith(kaal + "'"))))

    def seizoenen(ms):
        s = sorted(seizoen_van(m) for m in ms)
        return s[0], s[-1]

    offB = [m for m in M if m['c'] in OFFICIEEL and tijdperk(m) == 'B']
    alle_B = {m['o'] for m in offB}
    t1 = collections.Counter(m['o'] for m in offB if not heeft_logo(m['o']))
    t2 = {c: ms for c, ms in per_club.items() if c not in alle_B and not heeft_logo(c)}
    alle_tg = set(per_club)

    rijen = []
    w = rijen.append
    w('# Tegenstanders zonder logo')
    w('')
    w('Gegenereerd door `pipeline/beelden/logos_ontbrekend.py` (rol E) uit `site/data.json` en `site/clublogos.json`;')
    w('niet met de hand bewerken. De kolom *Gevonden (bron/licentie)* komt uit `pipeline/beelden/logos_gevonden.json`.')
    w('Zet een gevonden logo in `pipeline/clublogos.json` + `site/logos/`; daarna valt de club bij de volgende run van de lijst.')
    w('')
    w('**Hoe de lijst gemaakt is.** Tabel 1 telt precies zoals `build_stats.py` (`stats.json` → `dekking.logo.zonder_logo`,')
    w('dat alleen de top 25 geeft): tegenstanders in officiële duels (competitie, KNVB-beker, nacompetitie; de Intertoto van 1961 en 1978 is een zomertoernooi en telt niet mee) in het')
    w('betaald voetbal die geen logo hebben in `clublogos.json` en ook geen moederclub met logo (Jong X en X 2 krijgen het logo')
    w('van de moederclub, besluit Dave 10-12-2026). Tabel 2: alle andere tegenstanders zonder logo (amateurtijd vóór 1954,')
    w('oefenduels, niet meegetelde duels en duels van onbekend type), voor zover ze niet al in tabel 1 staan. De clubnaam is')
    w('de naam zoals in `data.json`. *Plaats*: uit de clubnaam tussen haakjes, anders de speelplaats als minstens twee uitduels')
    w('met bekende speelplaats alle in dezelfde plaats waren (dat is de speelplaats, niet per se de thuisplaats van de club); leeg = niet bekend uit de data.')
    w('*Land en status*: alleen als `pipeline/clubs_meta.txt` het zegt; leeg = niet bekend (niet gegokt).')
    w('*Naamovereenkomst met logo*: er is een logo onder een naam die met deze clubnaam begint (bijv. MVV → MVV Maastricht).')
    w('Dat is alleen een signaal, niet nagegaan: het kan dezelfde club zijn (dan is een alias in `pipeline/club_aliassen.json`')
    w('of een logoperiode genoeg), maar ook een andere club met een gelijke naam. Dave beslist.')
    w('')
    w('**Regel (docs/MEDIA.md, AFSPRAKEN *Inhoud en media*).** Logo\'s uit andere bronnen alleen met een vrije licentie')
    w('(bijv. Wikimedia Commons, vaak `PD-textlogo` of public domain wegens ouderdom) en met naamsvermelding; anders levert')
    w('Dave het logo aan. Logo\'s van tegenstanders zijn site-assets (`site/logos/`, `pipeline/clublogos.json`), niet de beeldbank.')
    w('')
    w('**Stap 2, opzoeken (20-12-2026).** Voor alle clubs van tabel 1: het nl.wikipedia-artikel en zijn infobox, de Commons-categorieën')
    w('met Nederlandse voetballogo\'s en (voor de top 40) bestandsnamen op Commons. Opgenomen alleen bij een vrije licentie of publiek domein')
    w('volgens Commons en als het logo bij de club en de tijd van de duels past; een veel later logo is niet opgenomen. Een SVG van Commons')
    w('staat als PNG van 500 px in `site/logos/` (Commons-weergave; het originele bestand was niet te downloaden). Tabel 2 is nog niet doorzocht.')
    w('')
    n1 = sum(t1.values()); n2 = sum(len(ms) for ms in t2.values())
    w(f'**Totalen.** Tegenstanders in de data: {len(alle_tg)}; met logo (of moederclub met logo): '
      f'{sum(1 for c in alle_tg if heeft_logo(c))}. Betaald voetbal officieel: {len(alle_B)} tegenstanders, '
      f'waarvan {len(t1)} zonder logo ({n1} duels). Overige tegenstanders zonder logo: {len(t2)} ({n2} duels).')
    w('')
    pl = json.load(open(PIPE_LOGOS, encoding='utf-8'))['clubs']
    ext = [(c, e) for c, l in sorted(pl.items()) for e in l if e.get('licentie')]
    if ext:
        w("## Opgenomen logo's uit een vrije bron")
        w('')
        w('Staan in `pipeline/clublogos.json` met `bron`, `licentie` en `auteur` (naamsvermelding) en vallen daarom niet meer onder de tabellen.')
        w('')
        w('| Club | Bestand | Periode | Licentie | Auteur | Bron |')
        w('|---|---|---|---|---|---|')
        for c, e in ext:
            per = f"{e.get('van') or '…'} t/m {e.get('tot') or '…'}" if e.get('van') or e.get('tot') else 'standaard (periode onbekend)'
            w(f"| {c} | `{e['bestand']}` | {per} | {e['licentie']} | {e['auteur']} | {e['bron']} |")
        w('')
    aan = [(c, t) for c, t in sorted(gev.items()) if t.startswith('aangeleverd')]
    if aan:
        w("## Aangeleverde logo's (na stap 2)")
        w('')
        w('Logo\'s die na het opzoeken zijn aangeleverd; ze staan in `pipeline/clublogos.json` en vallen daarom niet meer onder de tabellen.')
        w('')
        w('| Club | Gevonden (bron/licentie) |')
        w('|---|---|')
        for c, t in aan: w(f'| {c} | {t} |')
        w('')
    lp = [(c, t) for c, t in sorted(gev.items()) if t.startswith('Logopedia')]
    if lp:
        w("## Logo's per periode van Logopedia (22-12-2026)")
        w('')
        w('Op verzoek van Dave opgezocht op Logopedia (logos.fandom.com); geen naamsvermelding op de site (besluit Dave), wel per')
        w('bestand de bestandspagina hieronder. Logopedia-jaar J (wissel) = nieuw logo vanaf seizoen J/J+1. Alleen periodes met')
        w('duels van VVV; periodes zonder jaartal of met tegenstrijdige gegevens zijn niet opgenomen en staan in de toelichting.')
        w('')
        w('| Club | Gevonden (bron/periodes) |')
        w('|---|---|')
        for c, t in lp: w(f'| {c} | {t} |')
        w('')
    w('## 1. Betaald voetbal, officiële duels')
    w('')
    w('| # | Club | Duels officieel | Alle duels | Eerste seizoen | Laatste seizoen | Plaats | Land en status | Naamovereenkomst met logo | Gevonden (bron/licentie) |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for i, (c, n) in enumerate(sorted(t1.items(), key=lambda x: (-x[1], x[0])), 1):
        e, l = seizoenen([m for m in offB if m['o'] == c])
        w(f'| {i} | {c} | {n} | {len(per_club[c])} | {e} | {l} | {plaats(c, per_club[c])} | {status(c)} | {lijkt_op(c)} | {gevonden(c)} |')
    w('')
    w('Seizoenen in tabel 1: eerste en laatste seizoen met een officieel duel in het betaald voetbal.')
    w('')
    w('## 2. Amateurtijd, oefenduels en overige duels')
    w('')
    w('Duels: A = officieel in de amateurtijd, V = oefenduel, X/O = niet meegeteld of type onbekend.')
    w('')
    w('| # | Club | Duels | A | V | X/O | Eerste seizoen | Laatste seizoen | Plaats | Land en status | Naamovereenkomst met logo | Gevonden (bron/licentie) |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for i, (c, ms) in enumerate(sorted(t2.items(), key=lambda x: (-len(x[1]), x[0])), 1):
        a = sum(1 for m in ms if m['c'] in OFFICIEEL)
        v = sum(1 for m in ms if m['c'] == 'V')
        e, l = seizoenen(ms)
        w(f'| {i} | {c.replace("|", "/")} | {len(ms)} | {a} | {v} | {len(ms) - a - v} | {e} | {l} | {plaats(c, ms)} | {status(c)} | {lijkt_op(c)} | {gevonden(c)} |')
    w('')
    open(UIT, 'w', encoding='utf-8').write('\n'.join(rijen))
    print(f'{UIT}: tabel 1 {len(t1)} clubs ({n1} duels), tabel 2 {len(t2)} clubs ({n2} duels)')


if __name__ == '__main__':
    main()
