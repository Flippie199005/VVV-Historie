"""Aanvangstijden en het moment waarop een gespeeld duel automatisch wordt ingevoerd (chat C, besluit Dave 14-12-2026).

Eén plek voor alle regels over tijd; gebruikt door build_data.py (fixtures), build_week.py ("uitslag volgt"),
wedstrijd_invoeren.py (welke duels zijn aan de beurt) en de workflow wedstrijd-invoeren.yml (poort).

  afloop      = aanvang + DUUR_MIN        (90 min + rust + gemiddelde blessuretijd)
  invoertijd  = afloop + WACHT_MIN        (een uur na het laatste fluitsignaal; ESPN + het clubverslag op vvv-venlo.nl zijn dan
                                           de twee bronnen; Wikipedia vult kaarten, scheidsrechter en toeschouwers later aan: aanvullend())

Een verlenging of strafschoppenserie hoeft hier niet in: wedstrijd_invoeren.py voert pas in als ESPN het duel als
afgelopen meldt en probeert het anders bij de volgende poging opnieuw.

Bron van de aanvangstijd van een komend duel, in volgorde van voorrang:
  1. pipeline/fx_override.txt   (met de hand, bijv. bij een verplaatst duel)
  2. pipeline/aftraptijden.json (chat A; twee bronnen per tijd; ook voor gespeelde duels)
  3. pipeline/aftrap.json       (scripts/aftrap_ophalen.py, ESPN, één bron; sleutel = datum; vult alleen gaten, bij verschil een melding)
  4. niets bekend               -> STANDAARD_AANVANG
(1-3 worden door build_data.py in data.json gezet; dit bestand leest alleen fixtures[].t uit data.json.)

Draaien als poort in de workflow (vanuit pipeline/ of de hoofdmap):
  python3 pipeline/aftrap.py poort [--nu 2026-12-19T22:55] [--vers]     schrijft ja=0/1 naar $GITHUB_OUTPUT
"""
import json, os, sys
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
TZ = ZoneInfo('Europe/Amsterdam')
DUUR_MIN = 115                  # van de aftrap tot het laatste fluitsignaal (90 + 15 rust + ~10 blessuretijd)
WACHT_MIN = 60                  # zo lang na afloop wordt het duel ingevoerd
STANDAARD_AANVANG = '20:00'     # als de aanvangstijd niet bekend is
VERS_UREN = 6                   # een duel dat langer dan dit op invoer wacht, wordt alleen nog 3x per dag geprobeerd
CLUB_BRON = 'vvv-venlo.nl'      # naam van het clubverslag als bron (voorvoegsel van bronnenlijst[].naam)
AANVUL_DAGEN = 3          # een duel dat met het clubverslag is ingevoerd, wordt zo lang aangevuld met Wikipedia
AANVUL_POGINGEN = 3       # hoogstens zoveel automatische aanvullingen per duel
AF_NA_DAGEN = 7                 # een duel dat zo lang na de speeldatum nog niet is ingevoerd, geldt als verplaatst/afgelast


def aanvang(f):
    """Aanvangsmoment van een duel uit het programma (data.json → fixtures), in Nederlandse tijd."""
    return datetime.fromisoformat(f"{f['d']}T{f.get('t') or STANDAARD_AANVANG}").replace(tzinfo=TZ)


def afloop(f):
    return aanvang(f) + timedelta(minutes=DUUR_MIN)


def invoertijd(f):
    return afloop(f) + timedelta(minutes=WACHT_MIN)


def lees_aftrap(pad=None):
    """pipeline/aftrap.json → {datum: 'UU:MM'}; leeg als het bestand er niet is."""
    pad = pad or os.path.join(HERE, 'aftrap.json')
    if not os.path.exists(pad): return {}
    return {d: v['t'] for d, v in json.load(open(pad, encoding='utf-8')).get('tijden', {}).items() if v.get('t')}


def wachtend(data, wachtrij, nu=None, vers=False):
    """Duels uit het programma die aan de beurt zijn voor automatische invoer: de invoertijd is voorbij, het duel staat
    nog niet in data.json en niet al in de wachtrij. vers=True: alleen duels die minder dan VERS_UREN op invoer wachten."""
    nu = nu or datetime.now(TZ)
    gespeeld = {(m['d'], m['o']) for m in data['matches']}
    in_rij = {f"{w['velden'].get('d')}|{w['velden'].get('o')}" for w in wachtrij.get('wijzigingen', [])
              if w.get('type') == 'nieuwe_wedstrijd' and w.get('status') in ('nieuw', 'verwerkt')}
    uit = []
    for f in data.get('fixtures', []):
        if f.get('af') or (f['d'], f['o']) in gespeeld or f"{f['d']}|{f['o']}" in in_rij: continue
        if nu < invoertijd(f): continue
        if vers and nu >= invoertijd(f) + timedelta(hours=VERS_UREN): continue
        uit.append(f)
    return uit


def aanvullend(data, wachtrij, nu=None):
    """Duels die automatisch met ESPN + clubverslag zijn ingevoerd en nog moeten worden aangevuld met wat alleen Wikipedia geeft
    (kaarten, scheidsrechter, toeschouwers). Hoogstens AANVUL_POGINGEN automatische aanvullingen per duel, alleen binnen AANVUL_DAGEN,
    en na de eerste alleen zolang toeschouwers of scheidsrechter nog ontbreken (Wikipedia vult een pagina soms in delen aan; een
    aanvulling zet alleen in wat er nog niet staat). Om het uur geprobeerd (de poort draait elk kwartier, dit alleen in het eerste
    kwartier van het uur)."""
    nu = nu or datetime.now(TZ)
    if nu.minute >= 15: return []
    rij = wachtrij.get('wijzigingen', [])
    levend = ('nieuw', 'verwerkt')
    met_club = {w.get('doel') for w in rij if w.get('type') == 'nieuwe_wedstrijd' and w.get('door') == 'automatisch' and w.get('status') in levend
                and any((b.get('naam') or '').startswith(CLUB_BRON) for b in w.get('bronnen') or [])}
    pogingen = {}
    for w in rij:
        if w.get('type') == 'wedstrijd' and w.get('door') == 'automatisch' and w.get('status') in levend:
            pogingen[w.get('doel')] = pogingen.get(w.get('doel'), 0) + 1
    def nog_open(m):
        n = pogingen.get(m.get('wid'), 0)
        return n == 0 or (n < AANVUL_POGINGEN and not (m.get('a') and m.get('rf')))
    return [m for m in data['matches']
            if f"{m['d']}|{m['o']}" in met_club and nog_open(m)
            and 0 <= (nu.date() - date.fromisoformat(m['d'])).days <= AANVUL_DAGEN]


def poort(argv):
    nu = datetime.fromisoformat(argv[argv.index('--nu') + 1]).replace(tzinfo=TZ) if '--nu' in argv else datetime.now(TZ)
    data = json.load(open(os.path.join(HERE, '..', 'site', 'data.json'), encoding='utf-8'))
    rij = json.load(open(os.path.join(HERE, 'beheer', 'wijzigingen.json'), encoding='utf-8'))
    te = wachtend(data, rij, nu, vers='--vers' in argv)
    aan = aanvullend(data, rij, nu)
    print(nu.strftime('%Y-%m-%d %H:%M'), '- wacht op invoer:', [f"{f['n']} {f['d']} (invoertijd {invoertijd(f):%H:%M})" for f in te] or 'niets',
          '- aan te vullen met Wikipedia:', [f"{m['o']} {m['d']}" for m in aan] or 'niets')
    if os.environ.get('GITHUB_OUTPUT'):
        open(os.environ['GITHUB_OUTPUT'], 'a').write(f"ja={1 if te or aan else 0}\n")


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'poort': poort(sys.argv[2:])
    else: print(__doc__)
