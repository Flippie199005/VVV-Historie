"""Controle (alleen lezen): laden alle beelden die de site via R2 serveert?

Draait in GitHub Actions (beelden-naar-r2.yml met controle = 1), omdat het publieke beeldadres (opslag.json) niet overal bereikbaar is.
Schrijft niets, uploadt niets en verwijdert niets.

1. Elk R2-adres in site/beelden.json (bestand, thumb, ook in koppelingen) en site/media.json wordt opgevraagd (HEAD,
   bij een weigering GET met Range): status 200/206 en content-type image/* of video/*.
2. Voor elk bestand in site/foto/ dat de opruimrun (foto_naar_r2.py --verwijder) zou weghalen: staat het record op R2,
   en is het bestand op R2 even groot als het bestand in de repository (web = dezelfde bytes; thumb ook)? Een gedraaide of
   uitgesneden versie (web/<id>-r90-u....jpg) heeft andere bytes: daar telt alleen dat hij laadt.
3. Verwijst er in de site (beelden.json, media.json, data.json, clublogos.json, index.html, claude/) nog iets naar
   een lokaal foto/-pad?

Gebruik (vanuit de hoofdmap):  python3 pipeline/r2_controle.py [--max N]
Afloop 0 = alles in orde, 1 = er is iets mis (zie de lijst).
"""
import concurrent.futures as cf, json, os, re, sys, time, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
CAT = os.path.join(HERE, 'beelden', 'catalogus.json')
BASIS = json.load(open(os.path.join(HERE, 'beelden', 'opslag.json')))['web_basis_url'].rstrip('/')


def vraag(url, pogingen=4):
    """(status, content-type, lengte) of (0, fout, None)."""
    fout = ''
    for n in range(pogingen):
        for methode, kop in (('HEAD', {}), ('GET', {'Range': 'bytes=0-0'})):
            try:
                req = urllib.request.Request(url, method=methode, headers={'User-Agent': 'r2-controle', **kop})
                with urllib.request.urlopen(req, timeout=30) as r:
                    lengte = r.headers.get('Content-Length')
                    if methode == 'GET':   # Content-Range: bytes 0-0/12345
                        m = re.search(r'/(\d+)$', r.headers.get('Content-Range') or '')
                        lengte = m.group(1) if m else None
                    return r.status, r.headers.get('Content-Type') or '', int(lengte) if lengte else None
            except urllib.error.HTTPError as e:
                if e.code == 404: return 404, '', None
                fout = f'HTTP {e.code}'
                if e.code in (405, 501): continue      # HEAD niet toegestaan: probeer GET
                break
            except Exception as e:                       # time-out, verbinding
                fout = type(e).__name__; break
        time.sleep(2 * (n + 1))                          # afremmen bij veel verkeer
    return 0, fout, None


def adressen():
    """{url: [herkomst]} uit beelden.json en media.json."""
    uit = {}
    b = json.load(open(os.path.join(SITE, 'beelden.json'), encoding='utf-8'))
    for r in b['beelden']:
        for veld in ('bestand', 'thumb'):
            u = r.get(veld) or ''
            if u.startswith(BASIS): uit.setdefault(u, []).append(f"{r['id']}.{veld}")
        for k in r.get('koppelingen', []):
            u = k.get('thumb') or ''
            if u.startswith(BASIS): uit.setdefault(u, []).append(f"{r['id']}.koppeling.thumb")
    m = open(os.path.join(SITE, 'media.json'), encoding='utf-8').read()
    for u in re.findall(r'"(' + re.escape(BASIS) + r'/[^"]+)"', m):
        uit.setdefault(u, []).append('media.json')
    return uit


def opruimlijst(cat):
    """Wat foto_naar_r2.py --verwijder zou weghalen: [(id, lokaal pad, R2-adres)]."""
    nog = {x for b in cat['beelden'] for x in (b.get('bestand'), b.get('thumb'), *[v.get('bestand') for v in b.get('vervangen', [])]) if x}
    lijst = []
    for b in cat['beelden']:
        oud = b.get('aangeleverd_als') or ''
        if b.get('opslag') != 'r2' or not oud.startswith('foto/'): continue
        for p, sleutel in ((oud, b.get('bestand')), (oud.replace('.jpg', '_t.jpg'), b.get('thumb'))):
            if p not in nog and os.path.exists(os.path.join(SITE, p)):
                lijst.append((b['id'], p, f'{BASIS}/{sleutel}' if sleutel else None))
    return lijst


def lokale_verwijzingen():
    """Verwijzingen naar foto/... in de sitebestanden (geen gewone tekst als 'foto/kaart')."""
    pat = re.compile(r'''["'(/]foto/[\w.%-]+\.(?:jpe?g|png|webp|gif|mp4)''', re.I)
    uit = []
    paden = [os.path.join(SITE, f) for f in ('beelden.json', 'media.json', 'data.json', 'clublogos.json', 'stats.json', 'week.json', 'index.html')]
    for wortel, _, bestanden in os.walk(os.path.join(SITE, 'claude')):
        paden += [os.path.join(wortel, f) for f in bestanden if f.endswith(('.html', '.js', '.json', '.css'))]
    for p in paden:
        if not os.path.exists(p): continue
        for m in pat.finditer(open(p, encoding='utf-8', errors='replace').read()):
            uit.append((os.path.relpath(p, os.path.join(SITE, '..')), m.group(0)[1:]))
    return uit


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    cat = json.load(open(CAT, encoding='utf-8'))
    urls = adressen()
    if '--max' in argv: urls = dict(list(urls.items())[:int(argv[argv.index('--max') + 1])])
    opruim = opruimlijst(cat)
    te_vragen = set(urls) | {u for _, _, u in opruim if u}
    print(f'{len(urls)} R2-adressen uit beelden.json/media.json, {len(opruim)} bestanden in site/foto/ op de opruimlijst')
    with cf.ThreadPoolExecutor(8) as pool:
        lijst = sorted(te_vragen)
        antw = dict(zip(lijst, pool.map(vraag, lijst)))
    fout = []
    for u, herkomst in sorted(urls.items()):
        st, ct, _ = antw[u]
        if st not in (200, 206): fout.append(f'{u} ({", ".join(herkomst[:3])}): {st or ct}')
        elif not ct.startswith(('image/', 'video/')): fout.append(f'{u} ({", ".join(herkomst[:3])}): content-type {ct!r}')
    ok = len(urls) - len(fout)
    opruim_fout = []
    for bid, p, u in opruim:
        if not u: opruim_fout.append(f'{bid} {p}: record heeft geen R2-sleutel'); continue
        st, ct, lengte = antw[u]
        lokaal = os.path.getsize(os.path.join(SITE, p))
        if st not in (200, 206): opruim_fout.append(f'{bid} {p} -> {u}: {st or ct}')
        elif lengte is not None and lengte != lokaal and re.search(r'/(web|thumb)/b\d+\.jpg$', u): opruim_fout.append(f'{bid} {p} -> {u}: {lengte} bytes op R2, {lokaal} in de repository')
    verw = lokale_verwijzingen()
    regels = [f'## Controle R2 ({BASIS})', '',
              f'- R2-adressen in de site: {len(urls)}, in orde {ok}, niet in orde {len(fout)}',
              f'- site/foto/ op de opruimlijst: {len(opruim)}, op R2 en even groot {len(opruim) - len(opruim_fout)}, afwijkend {len(opruim_fout)}',
              f'- verwijzingen naar een lokaal foto/-pad in de site: {len(verw)}', '']
    for kop, lijst in (('Niet in orde', fout), ('Opruimlijst afwijkend', opruim_fout), ('Lokale verwijzingen', [f'{a}: {b}' for a, b in verw])):
        if lijst: regels += [f'### {kop}', ''] + [f'- {x}' for x in lijst[:300]] + ([f'- ... en nog {len(lijst) - 300}'] if len(lijst) > 300 else []) + ['']
    veilig = not fout and not opruim_fout and not verw
    regels.append('**Opruimrun (verwijder = 1) is veilig.**' if veilig else '**Opruimrun (verwijder = 1) nog niet draaien.**')
    tekst = '\n'.join(regels)
    print(tekst)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8').write(tekst + '\n')
    return 0 if veilig else 1


if __name__ == '__main__':
    sys.exit(main())
