"""Stadion per wedstrijd en stadiongeschiedenis (chat C).

Bron: pipeline/stadions.json (structuur: zie het _uitleg-blok en docs/DATAMODEL.md).
Wordt gebruikt door build_stats.py; schrijft zelf niets.

Voorrang per wedstrijd:
  1. stadions.json → wedstrijden[wedstrijd-ID]                (vastgelegd, met bron)
  2. veld `stadion` in data.json (tekst, bijv. "Sportpark De Berckt, Baarlo")
  3. thuisstadion van de thuisclub op die datum               (afgeleid: true)
Valt er niets te bepalen, dan heeft de wedstrijd geen stadion (onbekend).
"""
import json, os, re, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
VVV = 'VVV-Venlo'


def slug(t):
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')


def _in(datum, van, tot):
    """van/tot mogen JJJJ, JJJJ-MM of JJJJ-MM-DD zijn; tot ontbreekt = open."""
    if van and datum < van: return False
    if tot and datum[:len(tot)] > tot: return False
    return True


class Stadions:
    def __init__(self, pad=os.path.join(HERE, 'stadions.json')):
        bron = json.load(open(pad, encoding='utf-8'))
        self.reg = {k: dict(v) for k, v in bron.get('stadions', {}).items()}
        self.thuis = bron.get('thuisstadions', {})
        self.vast = bron.get('wedstrijden', {})
        self.alias = {}
        for sid, s in self.reg.items():
            for n in [s['naam'], *s.get('aliassen', []), *(x['naam'] for x in s.get('namen', []))]:
                self.alias[n.lower()] = sid
        self.fouten = []
        for club, rijen in self.thuis.items():
            for r in rijen:
                if r['st'] not in self.reg: self.fouten.append(f"thuisstadions[{club}]: onbekend stadion {r['st']}")
        for w, r in self.vast.items():
            if r.get('st') not in self.reg: self.fouten.append(f"wedstrijden[{w}]: onbekend stadion {r.get('st')}")
            if not r.get('bron'): self.fouten.append(f"wedstrijden[{w}]: bron ontbreekt")

    def naam_op(self, sid, datum):
        s = self.reg[sid]
        for n in reversed(s.get('namen', [])):      # overlap in een wisseljaar: de nieuwste naam wint
            if _in(datum, n.get('van'), n.get('tot')):
                return n['naam']
        return s['naam']

    def _uit_tekst(self, tekst):
        """Vrije tekst uit data.json → stadion-ID. Onbekend: nieuw record (alleen in de uitvoer), zodat niets verloren gaat."""
        sid = self.alias.get(tekst.lower())
        if sid: return sid
        naam, _, plaats = tekst.rpartition(', ')
        sid = slug(tekst)
        if sid not in self.reg:
            self.reg[sid] = {'naam': naam or tekst, 'plaats': plaats if naam else '', 'bronnen': [], 'uit_wedstrijddata': True}
            self.alias[tekst.lower()] = sid
        return sid

    def voor(self, m, wid):
        """→ {st, naam, afgeleid?, neutraal?, bron?} of None."""
        if wid in self.vast:
            r = self.vast[wid]
            x = {'st': r['st'], 'naam': self.naam_op(r['st'], m['d']), 'bron': r['bron']}
            if r.get('neutraal'): x['neutraal'] = True
            return x
        if m.get('stadion'):
            sid = self._uit_tekst(m['stadion'])
            return {'st': sid, 'naam': self.naam_op(sid, m['d'])}
        # bij een samengevoegde club met de naam van toen (`ot`, bijv. NAC in 1916) geen afgeleid thuisstadion van de huidige club:
        # de periodes in stadions.json beginnen pas bij het eerste bekende stadion (chat C, 30-12-2026)
        club = VVV if m.get('h') else (m.get('ot') or m['o'])
        if m.get('ploeg'): return None            # Sportclub Venlo '54 zonder stadion: onbekend
        for r in self.thuis.get(club, []):
            if _in(m['d'], r.get('van'), r.get('tot')):
                return {'st': r['st'], 'naam': self.naam_op(r['st'], m['d']), 'afgeleid': True}
        return None
