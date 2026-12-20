"""Gezag en twee-bronnenregel voor de beheerlaag (chat C, besluit Dave 16-12-2026).

Een item in de wachtrij heeft een *gezag*:
  'dave'  wat de beheerder zelf via beheer/beheer.html invoert (`door` = zijn naam, bijv. "Dave"), en wat een chat invoert op een uitdrukkelijk besluit
          van Dave over precies die waarde (`besluit_dave: true`). Dit wint van alle bronnen.
  'bron'  automatische invoer (`door: "automatisch…"`) en alles wat een chat zelf uit bronnen invoert (`door` begint met "chat"). Dit is gewone brondata en
          valt onder de regel voor toeschouwers (`a`) en doelpuntminuten (`ev`): bevestigen twee of meer bronnen een waarde,
          dan staat die; geven twee andere bronnen samen een andere waarde, dan volgt de site die twee.
Het gezag staat per veld in de laag (`rec['gezag']`); een later item over hetzelfde veld bepaalt het gezag van dat veld.

`waarnemingen` bij een item: wat elke bron afzonderlijk gaf, zodat de bouw de bronnen kan tellen:
  {'a':  [{'bron': 'ESPN 2026-12-11', 'w': 3281}, …],
   'ev': [{'bron': 'ESPN 2026-12-11', 'w': [11, 19, 38, …]}, …],    (minuten van alle doelpunten, in volgorde)
   'cd': [{'bron': 'ESPN 2026-12-19', 'w': ['0|geel|44|ghaddari', '1|geel|58|alex-schalk', …]}, …]}
        (kaarten als vaste sleutels "VVV?|geel/rood|minuut|persoons-ID of achternaam", gesorteerd; besluit Dave 19-12-2026:
         kaarten mogen op één bron rusten, latere bronnen controleren; zie besluit_cd)
"""
import re, unicodedata
from collections import Counter

GEZAGEN = ('dave', 'bron')
TWEEBRONNEN_VELDEN = ('a', 'ev', 'cd')     # velden met waarnemingen per bron (AFSPRAKEN, besluit Dave 15-12-2026; kaarten 19-12-2026)


def gezag_van(item):
    """Gezag van een wachtrij-item: uitdrukkelijk `gezag`, anders afgeleid uit `door` en `besluit_dave`."""
    g = item.get('gezag')
    if g in GEZAGEN: return g
    if item.get('besluit_dave') is True: return 'dave'
    door = str(item.get('door') or '').strip().lower()
    return 'bron' if door.startswith(('automatisch', 'chat')) else 'dave'     # het beheerscherm zet `door` op de naam van de beheerder


def tel(waarde, waarnemingen):
    """Aantal bronnen in `waarnemingen` ([{bron, w}]) dat precies `waarde` geeft."""
    return sum(1 for x in waarnemingen if x.get('w') == waarde)


def besluit_getal(item_waarde, waarnemingen, item_bronnen=0):
    """Twee-bronnenregel voor één getal (toeschouwers, één minuut). → (waarde, reden).
    `item_bronnen` = aantal bronnen van het item zelf, voor als er geen waarnemingen zijn.
    reden: None (blijft staan), 'twee_bronnen' (een andere waarde heeft twee of meer bronnen en de waarde van het item minder),
    'onbeslist' (twee verschillende waarden zonder meerderheid van twee)."""
    waarn = [x for x in waarnemingen if x.get('w') is not None]
    n_item = tel(item_waarde, waarn) if waarn else item_bronnen
    anders = Counter(x['w'] for x in waarn if x['w'] != item_waarde)
    if not anders: return item_waarde, None
    def dichtbij(w):
        return abs(w - item_waarde) if isinstance(w, (int, float)) and isinstance(item_waarde, (int, float)) else 0
    waarde, n = max(anders.items(), key=lambda kv: (kv[1], -dichtbij(kv[0])))
    if n >= 2 and n_item < 2: return waarde, 'twee_bronnen'
    if n_item >= 2 and n < 2: return item_waarde, None
    return item_waarde, 'onbeslist'


def minuut_getal(m):
    """Minuut als getal: 38, "38" of "90+2" (= 92)."""
    if isinstance(m, int): return m
    x = re.match(r'\s*(\d+)(?:\s*\+\s*(\d+))?', str(m or ''))
    return int(x.group(1)) + int(x.group(2) or 0) if x else None


def minuten(ev):
    return [minuut_getal(g.get('m')) for g in ev]


def besluit_ev(item_ev, waarnemingen, item_bronnen=0):
    """Twee-bronnenregel voor de doelpuntminuten. `item_ev` = lijst doelpunten met 'm' (minuut, getal of tekst); `waarnemingen` =
    [{bron, w: [minuten]}]. Alleen bronnen met evenveel doelpunten tellen mee. Per doelpunt beslist `besluit_getal`.
    → (nieuwe lijst, [wijzigingen]); wijziging = {'nr', 'was', 'nu', 'reden', 'bronnen'}."""
    nieuw = [dict(g) for g in item_ev]
    klaar = [x for x in waarnemingen if isinstance(x.get('w'), list) and len(x['w']) == len(item_ev)]
    wijz = []
    if not klaar: return nieuw, wijz
    for i, g in enumerate(nieuw):
        huidig = minuut_getal(g.get('m'))
        per = [{'bron': x['bron'], 'w': x['w'][i]} for x in klaar]
        waarde, reden = besluit_getal(huidig, per, item_bronnen)
        if reden:
            wijz.append({'nr': i + 1, 'was': huidig, 'nu': waarde, 'reden': reden,
                         'bronnen': sorted(x['bron'] for x in per if x['w'] == (waarde if reden == 'twee_bronnen' else huidig))})
        if reden == 'twee_bronnen': g['m'] = waarde if isinstance(g.get('m'), int) else str(waarde)
    return nieuw, wijz


def _achternaam(t):
    t = unicodedata.normalize('NFKD', str(t or '')).encode('ascii', 'ignore').decode().lower()
    w = re.findall(r'[a-z]+', t)
    return w[-1] if w else ''


def kaart_sleutel(k):
    """Vaste sleutel van één kaart voor de vergelijking tussen bronnen: VVV (1/0), geel of rood (tweede geel = rood), minuut,
    persoons-ID (VVV) of achternaam (tegenstander)."""
    v = 1 if k.get('v') else 0
    soort = 'geel' if k.get('k') == 'y' else 'rood'
    wie = k.get('id') if v and k.get('id') else _achternaam(k.get('p') or k.get('naam'))
    return f"{v}|{soort}|{minuut_getal(k.get('m'))}|{wie}"


def kaarten_w(cd):
    return sorted(kaart_sleutel(k) for k in cd or [])


def besluit_cd(item_cd, waarnemingen):
    """Kaarten (besluit Dave 19-12-2026): één bron is genoeg; latere bronnen controleren. → (aantal bronnen dat elke kaart van de site
    bevestigt, reden). reden None = geen tegenspraak; 'onbeslist' = een andere bron geeft andere kaarten en geen van beide heeft er twee;
    'twee_bronnen' = twee of meer bronnen geven samen andere kaarten dan de site (de site past dat niet zelf aan: melden).
    Een waarneming met `deel: true` (20-12-2026) bevestigt alleen de kaarten die erin staan (bijv. een krantenverslag dat één kaart noemt),
    geen volledige kaartlijst. Een volledige lijst die alleen kaarten mist die elk door twee bronnen bevestigd zijn, telt niet als tegenspraak."""
    fp = kaarten_w(item_cd)
    waarn = [x for x in waarnemingen if isinstance(x.get('w'), list)]
    vol = [x for x in waarn if not x.get('deel')]
    conf = {k: sum(1 for x in waarn if k in x['w']) for k in fp}
    n_vol = sum(1 for x in vol if x['w'] == fp)
    n_item = min(conf.values()) if fp else n_vol
    def verklaard(x):        # mist alleen kaarten die elk twee bronnen hebben, en noemt geen kaart die niet op de site staat
        return set(x['w']) <= set(fp) and all(conf[k] >= 2 for k in fp if k not in x['w'])
    anders = Counter(tuple(x['w']) for x in vol if x['w'] != fp and not verklaard(x))
    if not anders: return n_item, None
    n = max(anders.values())
    if n >= 2 and n_vol < 2: return n_vol, 'twee_bronnen'
    if n_vol >= 2: return n_vol, None
    return n_vol, 'onbeslist'


def voeg_waarnemingen_samen(*delen):
    """Voegt waarnemingen van meerdere items samen; per veld één regel per bron (de latere vervangt de eerdere)."""
    uit = {}
    for d in delen:
        for veld, lijst in (d or {}).items():
            for x in lijst:
                rest = [y for y in uit.get(veld, []) if y['bron'] != x['bron']]
                uit[veld] = rest + [x]
    return uit


def check_waarnemingen(w):
    """Controle voor verwerk_wachtrij.py: geeft een foutmelding (tekst) of None."""
    if not isinstance(w, dict): return 'waarnemingen moet een object zijn'
    for veld, lijst in w.items():
        if veld not in TWEEBRONNEN_VELDEN: return f'waarnemingen: onbekend veld "{veld}" (kan: {", ".join(TWEEBRONNEN_VELDEN)})'
        if not isinstance(lijst, list): return f'waarnemingen.{veld} moet een lijst zijn'
        for x in lijst:
            if not isinstance(x, dict) or not x.get('bron'): return f'waarnemingen.{veld}: elke regel heeft een bron'
            if veld == 'a' and not (isinstance(x.get('w'), int) and x['w'] >= 0): return 'waarnemingen.a: w is een aantal toeschouwers'
            if veld == 'ev' and not (isinstance(x.get('w'), list) and all(isinstance(m, int) and 0 <= m <= 150 for m in x['w'])):
                return 'waarnemingen.ev: w is een lijst minuten'
            if veld == 'cd' and not (isinstance(x.get('w'), list) and all(isinstance(m, str) for m in x['w'])):
                return 'waarnemingen.cd: w is een lijst kaartsleutels'
            if x.get('deel') not in (None, True, False): return f'waarnemingen.{veld}: deel moet true of false zijn'
            if x.get('deel') and veld != 'cd': return 'waarnemingen: deel (bron bevestigt alleen enkele gebeurtenissen) kan alleen bij cd'
    return None
