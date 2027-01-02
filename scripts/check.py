"""Controles die bij elke push draaien (en lokaal: python3 scripts/check.py).

FOUT  -> de build faalt
LET OP -> wordt gemeld, maar blokkeert niet
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "pipeline"))
from speelduur import noemt_verlenging   # dezelfde regel als build_stats.py
from overlijden import fout_in as _ovl_fout   # onvolledige sterfdatum (dj)
SITE = os.path.join(ROOT, "site")
errors, warnings = [], []

# duels waar `pen` gelijk mag zijn (geen winnaar van de serie); zie DATAMODEL, veld `pen`
PEN_GELIJK_TOEGESTAAN = {("1983-05-03", "SVV")}

def load(name):
    try:
        with open(os.path.join(SITE, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:  # noqa: BLE001
        errors.append(f"{name} is geen geldige JSON: {e}")
        return None

data = load("data.json")
media = load("media.json")
version = load("version.json")

if data:
    for key in ["players", "matches", "staff", "types", "squads", "tables", "fmt"]:
        if key not in data:
            errors.append(f"data.json mist veld '{key}'")
    if data.get("fmt") not in (2, 3, 4):
        errors.append(f"data.json fmt is {data.get('fmt')}; de site (assets/logic.js, DATA_FMT) kent alleen 2, 3 en 4")
    elif data.get("fmt") != 4:
        warnings.append(f"data.json fmt is {data.get('fmt')}, verwacht 4 (docs/DATAMODEL.md, Versies)")
    # Intertoto = zomertoernooi, telt niet mee (besluit Dave 28-12-2026)
    if any(m.get("c") == "E" for m in data.get("matches", [])) or "E" in (data.get("types") or {}):
        errors.append("type E (Europees) komt weer voor; de Intertoto telt niet mee (besluit Dave 28-12-2026)")
    _zt = [m for m in data.get("matches", []) if m.get("toernooi") == "Zomertoernooi (Intertoto)"]
    if len(_zt) != 12 or any(m.get("c") != "V" for m in _zt):
        errors.append(f"zomertoernooi (Intertoto): {len(_zt)} duels, verwacht 12 met c V")
    for _p in data.get("players", []) + data.get("staff", []):   # bijnamen (besluit Dave 29-12-2026)
        _bj = _p.get("bijn")
        if _bj is None: continue
        if not _bj or len(set(_bj)) != len(_bj) or any(b in (_p["n"], _p["n"].split()[0]) for b in _bj) or not _p.get("pbron"):
            errors.append(f"bijnamen van {_p.get('id')} ongeldig: {_bj} (zie DATAMODEL, bijn)")
    for _p in data.get("players", []) + data.get("staff", []):   # andere schrijfwijzen (besluit Dave 29-12-2026)
        _sw = _p.get("sw")
        if _sw is None: continue
        _niet = {x.lower() for x in [_p["n"], _p.get("fn") or ""] + list(_p.get("bijn") or []) if x}
        if not _sw or any(not isinstance(x, str) or not x.strip() or x.lower() in _niet for x in _sw) or len({x.lower() for x in _sw}) != len(_sw):
            errors.append(f"schrijfwijzen van {_p.get('id')} ongeldig: {_sw} (zie DATAMODEL, sw)")
    for _p in data.get("players", []) + data.get("staff", []):   # onvolledige sterfdatum dj (besluit Dave 29-12-2026)
        _f = _ovl_fout(_p)
        if _f: errors.append(f"overlijden van {_p.get('id')}: {_f} (zie DATAMODEL, dj)")
        _tl = _p.get("toel")   # toelichting voor de lezer: precies nl, de en en, alle drie ingevuld
        if _tl is not None and not (isinstance(_tl, dict) and set(_tl) == {"nl", "de", "en"} and all(isinstance(x, str) and x.strip() for x in _tl.values())):
            errors.append(f"toelichting van {_p.get('id')} ongeldig: {_tl} (zie DATAMODEL, toel: nl, de en en)")
    if any("raw" in m for m in data.get("matches", [])):
        errors.append("matches[].raw staat weer in data.json (letterlijke tekst van de oude historiesite, besluit Dave 24-12-2026)")
    np = len(data.get("players", []))
    for mi, m in enumerate(data.get("matches", [])):
        for l in m.get("lu", []):
            if not (0 <= l[0] < np):
                errors.append(f"wedstrijd {mi} ({m.get('d')}): opstelling verwijst naar onbekende speler {l[0]}")
        if m.get("c") not in data.get("types", {}):
            errors.append(f"wedstrijd {mi} ({m.get('d')}): onbekend type {m.get('c')}")
        # gelijke strafschoppenserie alleen bij VVV – SVV 3-5-1983 (extra competitie, besluit Dave 19-12-2026); elders heeft de serie een winnaar
        _pen = m.get("pen")
        if _pen and len(_pen) == 2 and _pen[0] == _pen[1] and (m.get("d"), m.get("o")) not in PEN_GELIJK_TOEGESTAAN:
            errors.append(f"wedstrijd {m.get('wid') or mi} ({m.get('o')}): strafschoppenserie {_pen[0]}-{_pen[1]} zonder winnaar; "
                          "een gelijke serie mag alleen bij VVV – SVV 3-5-1983 (besluit Dave 19-12-2026)")
    dates = [m["d"] for m in data.get("matches", [])]
    if dates != sorted(dates):
        errors.append("matches zijn niet op datum gesorteerd")
    if version and data.get("generated") != version.get("generated"):
        warnings.append("version.json en data.json hebben een verschillende 'generated'-datum")

    # Vaste wedstrijd-ID's (besluit Dave 14-12-2026): elk duel heeft `wid`; op dagen met meer dan één duel staat
    # elk duel vast in pipeline/wedstrijd_ids.json, zodat een ID nooit verschuift (beelden, verwijzingen).
    _ms = data.get("matches", [])
    _wids = [m.get("wid") for m in _ms]
    if None in _wids:
        errors.append(f"{_wids.count(None)} wedstrijden zonder 'wid' (draai pipeline/build_data.py)")
    else:
        if len(set(_wids)) != len(_wids):
            errors.append("wedstrijd-ID's (wid) zijn niet uniek")
        _regp = os.path.join(ROOT, "pipeline", "wedstrijd_ids.json")
        try:
            _reg = json.load(open(_regp, encoding="utf-8")).get("ids", {}) if os.path.exists(_regp) else {}
        except Exception as e:  # noqa: BLE001
            _reg = {}
            errors.append(f"pipeline/wedstrijd_ids.json is geen geldige JSON: {e}")
        _dag = {}
        for _m in _ms:
            _dag.setdefault(_m["d"], []).append(_m)
        _zonder, _anders, _volgorde = [], [], []
        for _dt, _lst in _dag.items():
            if len(_lst) < 2:
                continue
            for _m in _lst:
                _k = f"{_dt}|{_m['o']}"
                if _k not in _reg:
                    _zonder.append(_k)
                elif _reg[_k] != _m["wid"]:
                    _anders.append(f"{_k}: register {_reg[_k]}, data {_m['wid']}")
            _nrs = [1 if x["wid"] == _dt else int(x["wid"].rsplit("-", 1)[1]) for x in _lst]
            if _nrs != sorted(_nrs) or _nrs != list(range(1, len(_nrs) + 1)):
                _volgorde.append(_dt)
        if _zonder:
            errors.append(f"{len(_zonder)} duel(s) op een dag met meer dan één duel staan niet in pipeline/wedstrijd_ids.json "
                          f"({', '.join(_zonder[:3])}): draai pipeline/build_data.py en commit dat bestand mee")
        if _anders:
            errors.append(f"wedstrijd-ID wijkt af van pipeline/wedstrijd_ids.json: {'; '.join(_anders[:3])}")
        if _volgorde:
            warnings.append(f"duels op {', '.join(_volgorde[:3])} hebben ID's die niet 1, 2, 3 volgen op volgorde "
                            f"(een duel is weggehaald?); de frontend die ID's nog zelf afleidt, wijkt daar af van 'wid'")

# minuten na de speelduur (veld duur, standaard 90; verlenging 30 als de notitie het noemt)
if data:
    import re as _re
    _te_laat = []
    for _m in data.get("matches", []):
        _duur = int(_m.get("duur") or 90)
        _verl = _m.get("verlenging")
        if _verl is None:
            _verl = 30 if noemt_verlenging(_m.get("note")) else 0
        _grens = _duur + int(_verl) + 5          # +5: blessuretijd zonder '+'-notatie
        for _e in (_m.get("ev") or []) + (_m.get("cd") or []):
            _r = _re.match(r"\s*(\d+)", str(_e.get("m") or ""))
            if _r and int(_r.group(1)) > _grens and int(_r.group(1)) <= 130:
                _te_laat.append(f"{_m['d']} {_m['o']} ({_e['m']}' bij duur {_duur})")
    if _te_laat:
        warnings.append(f"{len(_te_laat)} doelpunt-/kaartminuten na de speelduur, bijv. {', '.join(_te_laat[:3])}")
stats = load("stats.json")
week = load("week.json")
if stats:
    st_ids = set(stats.get("stadions", {}))
    if not st_ids:
        errors.append("stats.json mist 'stadions' (draai pipeline/build_stats.py)")
    for w, x in stats.get("stadion_per_wedstrijd", {}).items():
        if x.get("st") not in st_ids:
            errors.append(f"stats.json: wedstrijd {w} verwijst naar onbekend stadion {x.get('st')}")
    zs = stats.get("dekking", {}).get("zonder_stadion", {})
    if zs.get("officieel_betaald"):
        warnings.append(f"{zs['officieel_betaald']} officiële profduels zonder stadion (aanvullen in pipeline/stadions.json, chat A)")
    dl = stats.get("dekking", {}).get("logo", {})
    if dl.get("zonder_logo"):
        warnings.append(f"{dl['zonder_logo']} van de {dl['tegenstanders_betaald']} tegenstanders in het betaald voetbal hebben geen logo (pipeline/clublogos.json, chat E)")
    if not dl.get("vvv_periodes"):
        warnings.append("VVV-Venlo heeft nog geen logo's per periode (beeldbank, rol clublogo, chat E)")

# ondersteunende staf (f S) mag alleen met twee bronnen (AFSPRAKEN); bij een persoon van beheer telt de beheerbron
_s2 = [x['n'] for x in data.get('staff', []) if x.get('f') == 'S' and len(x.get('src') or []) < 2 and not x.get('pbron')]
if _s2:
    warnings.append(f"ondersteunende staf met minder dan twee bronnen ({len(_s2)}): {', '.join(_s2[:5])}")
# bronvermeldingen zonder naam van Dave (AFSPRAKEN, "Houd bronvermeldingen schoon"); notities en beoordelingen tellen niet mee
import re as _re
_BRONSLEUTELS = {"bronnen", "bronnenlijst", "pbron", "src", "srcs", "bron"}
_dave = set()
def _bronteksten(x, in_bron=False):
    if isinstance(x, dict):
        for k, v in x.items():
            if in_bron and k == "naam" and isinstance(v, str): yield v
            elif k in _BRONSLEUTELS or in_bron and k not in ("notitie", "beoordeling", "link", "url"): yield from _bronteksten(v, True)
            elif not in_bron: yield from _bronteksten(v, False)
    elif isinstance(x, list):
        for v in x: yield from _bronteksten(v, in_bron)
    elif in_bron and isinstance(x, str): yield x
for _t in _bronteksten(data):
    if _re.search(r"\bDave\b", _t): _dave.add(_t)
if _dave:
    warnings.append(f"naam van Dave in een bronvermelding ({len(_dave)}): " + "; ".join(sorted(_dave)[:4]) + (" …" if len(_dave) > 4 else "")
                    + " (AFSPRAKEN: noem de bron zelf, bijv. de krant met datum, of \"beheerder\")")
# koppeling waarschijnlijk (besluit Dave 30-12-2026): zegt de notitie in de brondata dat de koppeling met akte of bidprentje
# waarschijnlijk is, dan hoort de vlag `koppeling: "waarschijnlijk"` in personen_extra.json (data.json `kop`)
if data:
    _KW = re.compile(r"[Kk]oppeling[^.]{0,80}waarschijnlijk")
    _kop = {p["id"] for p in data.get("players", []) + data.get("staff", []) if p.get("kop")}
    _zonder = []
    try:
        _pe = json.load(open(os.path.join(ROOT, "pipeline", "personen_extra.json"), encoding="utf-8"))["personen"]
        _zonder += [k for k, v in _pe.items() if _KW.search(v.get("notitie") or "") and k not in _kop]
        _sn = {x: p["id"] for p in data.get("staff", []) for x in (p.get("fn"), p["n"]) if x}
        for _l in open(os.path.join(ROOT, "pipeline", "club.txt"), encoding="utf-8"):
            _c = _l.rstrip("\n").split("¦")
            if not _l.startswith("#") and len(_c) > 11 and _KW.search(_c[10] + " " + _c[11]):
                _id = _sn.get(_c[2]) or _sn.get(_c[1], _c[1])
                if _id not in _kop: _zonder.append(_id)
    except (OSError, KeyError, ValueError) as _e:
        warnings.append(f"koppelingsvlag niet te controleren: {_e}")
    if _zonder:
        warnings.append(f"notitie zegt 'koppeling waarschijnlijk' maar de vlag ontbreekt ({len(_zonder)}): {', '.join(sorted(set(_zonder))[:6])}"
                        " (zet koppeling: \"waarschijnlijk\" in personen_extra.json, zie DATAMODEL kop)")
# clubnaam in een VVV-stand die niet de naam uit de wedstrijden van dat seizoen is (dan geen link naar de clubpagina; chat C 30-12-2026):
# een stand-naam zonder duel onder die naam, terwijl een duel van dat seizoen een gelijkende naam heeft. Oplossen in
# pipeline/club_aliassen.json (`overal` of `standen`); een terechte uitzondering in `standen_uitzonderingen` met reden.
import collections as _col
def _clubsleutel(n):
    n = re.sub(r"\([^)]*\)", " ", n.lower().replace("’", "'").replace("‘", "'"))
    return [x for x in re.split(r"[^a-z0-9äöüé]+", n) if x and x not in ("vv", "sc", "fc", "rfc", "sv", "sportclub", "rkvv", "t")]
def standnamen_zonder_duel(data, uitz):
    def sz(m):
        if m.get("s"): return m["s"]
        y, mo = int(m["d"][:4]), int(m["d"][5:7]); return f"{y}-{y+1}" if mo >= 7 else f"{y-1}-{y}"
    per = _col.defaultdict(set)
    for m in data.get("matches", []): per[sz(m)].add(m["o"])
    standen = [(s, t.get("rows") or []) for s, t in data.get("tables", {}).items()]
    standen += [(s, (g.get("stand") or {}).get("rows") or []) for s, v in data.get("nacompetitie", {}).items() for g in v.get("groepen", [])]
    standen += [(s, x["stand"].get("rows") or []) for s, v in data.get("seizoen_delen", {}).items() for x in v if isinstance(x.get("stand"), dict)]
    uit = []
    for s, rows in standen:
        namen = {r[1] for r in rows}
        for r in rows:
            if (len(r) > 9 and r[9]) or r[1] in per[s] or f"{s}|{r[1]}" in uitz: continue
            k = _clubsleutel(r[1])
            kand = []
            for o in per[s]:
                ko = _clubsleutel(o)
                if o in namen or not k or not ko: continue
                if ko[0] == k[0] or " ".join(k) in " ".join(ko) or " ".join(ko) in " ".join(k): kand.append(o)
            if kand: uit.append(f"{s}: {r[1]} (wedstrijden: {', '.join(sorted(kand))})")
    return sorted(set(uit))
if data:
    try:
        _uz = json.load(open(os.path.join(ROOT, "pipeline", "club_aliassen.json"), encoding="utf-8")).get("standen_uitzonderingen", {})
    except (OSError, ValueError):
        _uz = {}
    _sz_ = standnamen_zonder_duel(data, _uz)
    if _sz_:
        warnings.append(f"clubnaam in een stand anders dan in de wedstrijden van dat seizoen ({len(_sz_)}): " + "; ".join(_sz_[:4])
                        + (" …" if len(_sz_) > 4 else "") + " (pipeline/club_aliassen.json: overal of standen)")
# berekende, onvolledige stand (tables[s].berekend = {duels, van}; chat C, 1-1-2027): sluitend en niet samen met tussenstand
if data:
    import berekende_stand as _bs
    for _s, _t in sorted((data.get("tables") or {}).items()):
        for _f in _bs.fouten(_t):
            errors.append(f"tables {_s}: {_f} (pipeline/berekende_stand.py)")
    # uitslag na een toegewezen protest, alleen weergave (matches[].na_protest, 1-1-2027)
    for _m in data.get("matches", []):
        for _f in _bs.na_protest_fouten(_m):
            errors.append(f"{_m.get('d')} {_m.get('o')}: {_f} (pipeline/berekende_stand.py)")
# oprichters als persoon (2-1-2027): geen interne grond, persoon alleen zeker/waarschijnlijk en bestaand, opr klopt met oprichting
if data:
    _pers = {p.get("id"): p for p in data.get("players", []) + data.get("staff", [])}
    _verw = {}
    for _x in (data.get("oprichting") or {}).get("oprichters", []):
        if "persoon_grond" in _x: errors.append(f"oprichter {_x.get('naam')}: persoon_grond (intern) staat in data.json")
        if _x.get("persoon"):
            if _x.get("persoon_koppeling") not in ("zeker", "waarschijnlijk"):
                errors.append(f"oprichter {_x.get('naam')}: persoon {_x['persoon']} gepubliceerd met koppeling {_x.get('persoon_koppeling')!r}")
            elif _x["persoon"] not in _pers: errors.append(f"oprichter {_x.get('naam')}: persoon {_x['persoon']} bestaat niet")
            else: _verw[_x["persoon"]] = min(_verw.get(_x["persoon"], 9), 1 if _x["persoon_koppeling"] == "zeker" else 2)
        elif _x.get("persoon_koppeling"): errors.append(f"oprichter {_x.get('naam')}: persoon_koppeling zonder persoon")
    for _p in data.get("players", []) + data.get("staff", []):
        if _p.get("opr") != _verw.get(_p.get("id")): errors.append(f"{_p.get('id')}: opr {_p.get('opr')!r}, verwacht {_verw.get(_p.get('id'))!r} (oprichting.oprichters)")
# samengevoegde personen: oud ID door niemand gebruikt, nieuw ID bestaat (build_data.py stopt al; dit vangt een handmatige data.json)
if data:
    _pids = {p.get("id") for p in data.get("players", []) + data.get("staff", [])}
    for _o, _x in (data.get("id_samengevoegd") or {}).items():
        if _o in _pids or _x.get("id") not in _pids:
            errors.append(f"id_samengevoegd {_o} → {_x.get('id')}: oud ID nog in gebruik of nieuw ID bestaat niet")
# interne opmerkingen in de gepubliceerde bestanden (publicatiefilter pipeline/publicatie.py; besluit Dave 29-12-2026)
from publicatie import interne_resten as _intern
for _naam, _obj in (("data.json", data), ("media.json", media), ("stats.json", load("stats.json")), ("week.json", load("week.json")),
                    ("beelden.json", load("beelden.json"))):
    _r = _intern(_obj) if _obj else []
    if _r:
        errors.append(f"{_naam}: interne opmerking in de gepubliceerde tekst ({len(_r)}): " + "; ".join(f"{p}: {t[:80]}" for p, t in _r[:3])
                      + " (vul pipeline/publicatie.py aan of pas de brondata aan)")
try:
    import json as _j, os as _o
    _lp = _o.path.join(_o.path.dirname(__file__), "..", "pipeline", "beheer", "beheer_data.json")
    if _o.path.exists(_lp):
        _laag = _j.load(open(_lp, encoding="utf-8"))
        _zb = [k for deel in ("wedstrijden", "nieuwe_wedstrijden", "amateur", "personen", "nieuwe_personen", "selecties")
               for k, v in _laag.get(deel, {}).items() if any(b.get("naam") == "beheerder (geen bron opgegeven)" for b in v.get("bronnen", []))]
        if _zb:
            warnings.append(f"beheerinvoer zonder bron ({len(_zb)}): {', '.join(_zb[:5])}{' …' if len(_zb) > 5 else ''} (bron aanvullen in het beheerscherm)")
    _ov = _o.path.join(_o.path.dirname(__file__), "..", "pipeline", "beheer", "overschreven.json")
    if _o.path.exists(_ov):
        _ovj = _j.load(open(_ov, encoding="utf-8"))
        _ob = _ovj.get("onbeslist") or []
        if _ob:
            warnings.append(f"twee-bronnenregel onbeslist ({len(_ob)}): " + ", ".join(f"{z['sleutel']} {z['veld']}" for z in _ob[:4]) + " (één bron tegen één; meer bronnen nodig, zie overschreven.json)")
        _ze = _ovj.get("zonder_effect") or []
        if _ze:
            warnings.append(f"selectie-acties zonder effect ({len(_ze)}): " + ", ".join(f"{z['speler']} {z['actie']} {z['seizoen']}" for z in _ze[:5]))
    _wp = _o.path.join(_o.path.dirname(__file__), "..", "pipeline", "beheer", "wijzigingen.json")
    if _o.path.exists(_wp):
        _nw = [w["id"] for w in _j.load(open(_wp, encoding="utf-8"))["wijzigingen"] if w.get("status") == "nieuw"]
        if _nw:
            warnings.append(f"wachtrij: {len(_nw)} item(s) nog niet verwerkt ({', '.join(_nw[:5])}); dat doet beheer-bouwen.yml")
except Exception as _e:
    errors.append(f"beheerlaag niet te lezen: {_e}")
if week:
    for key in ["peildatum", "jubilea", "mijlpalen", "weetjes", "achterstand"]:
        if key not in week:
            errors.append(f"week.json mist veld '{key}'")
    from datetime import date as _d, timedelta as _td
    _peil = _d.fromisoformat(week["peildatum"])
    if "jarigen_nu" not in week:
        errors.append("week.json mist veld 'jarigen_nu'")
    for j in week.get("jarigen_nu", []):
        if abs((_d.fromisoformat(j["d"]) - _peil).days) > 1 or j.get("dag") not in ("gisteren", "vandaag", "morgen"):
            errors.append(f"week.json jarigen_nu: {j.get('naam')} ({j.get('d')}) valt buiten gisteren/vandaag/morgen")
    for a in week.get("achterstand", []):
        warnings.append(f"programma: {a['n']} ({a['d']}) is gespeeld maar staat nog niet in data.json (UPDATE.md)")

if data:
    # Programma en automatische invoer (pipeline/aftrap.py): de invoer start een uur na afloop = aanvang + 115 min.
    import datetime as _dt
    _vandaag = _dt.date.today()
    _gespeeld = {(m["d"], m["o"]) for m in data.get("matches", [])}
    _zonder_tijd = [f"{f['n']} ({f['d']})" for f in data.get("fixtures", [])
                    if not f.get("af") and not f.get("t") and (f["d"], f["o"]) not in _gespeeld
                    and _vandaag.isoformat() <= f["d"] <= (_vandaag + _dt.timedelta(days=14)).isoformat()]
    if _zonder_tijd:
        warnings.append(f"aanvangstijd onbekend voor {', '.join(_zonder_tijd[:3])}: de invoer rekent met 20:00 "
                        "(scripts/aftrap_ophalen.py haalt hem bij ESPN; anders een regel in pipeline/fx_override.txt)")
    _vervallen = [f"{f['n']} ({f['d']})" for f in data.get("fixtures", [])
                  if f.get("af") and (f["d"], f["o"]) not in _gespeeld and f["d"] >= (data.get("squad", {}).get("s") or "2000")[:4] + "-07-01"]
    if _vervallen:
        warnings.append(f"programma: {len(_vervallen)} duel(s) niet ingevoerd en al meer dan 7 dagen voorbij ({', '.join(_vervallen[:3])}): "
                        "verplaatst of afgelast? Zet een regel in pipeline/fx_override.txt")

if media:
    def paths(x):
        if isinstance(x, dict):
            for k, v in x.items():
                if k in ("src", "thumb", "logo") and isinstance(v, str):
                    yield v
                else:
                    yield from paths(v)
        elif isinstance(x, list):
            for v in x:
                yield from paths(v)
    for p in paths(media):
        if not p.startswith("http") and not os.path.exists(os.path.join(SITE, p)):
            errors.append(f"media.json verwijst naar ontbrekend bestand {p}")

for d in ("foto", "logos", "assets"):
    full = os.path.join(SITE, d)
    if not os.path.isdir(full):
        continue
    for root, _, files in os.walk(full):
        for fn in files:
            size = os.path.getsize(os.path.join(root, fn))
            rel = os.path.relpath(os.path.join(root, fn), SITE)
            if size > 50 * 1024 * 1024:
                errors.append(f"{rel} is groter dan 50 MB")
            elif size > 1024 * 1024:
                warnings.append(f"{rel} is {size // 1024} KB (richtlijn max. 1 MB, zie docs/MEDIA.md)")

# Afspraak opdrachtgever: geen links naar de oude historiesite (het adres in delen, zodat het nergens letterlijk staat)
OUDE_SITE = r"https?://" + r"\.".join(["historie", "vvv-venlo", "nl"])
for root, _, files in os.walk(SITE):
    for fn in files:
        if fn.endswith((".html", ".js", ".css", ".json")):
            p = os.path.join(root, fn)
            with open(p, encoding="utf-8", errors="ignore") as f:
                n = len(re.findall(OUDE_SITE, f.read()))
            if n:
                warnings.append(f"{os.path.relpath(p, SITE)} bevat {n} link(s) naar de oude historiesite")

for w in warnings:
    print("LET OP:", w)
for e in errors:
    print("FOUT:", e)
print(f"{len(errors)} fout(en), {len(warnings)} waarschuwing(en)")
sys.exit(1 if errors else 0)
