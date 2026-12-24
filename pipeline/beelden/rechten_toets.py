#!/usr/bin/env python3
"""Rechtentoets van de beeldbank → docs/RECHTEN.md (rol E).

Opdracht Dave 24-12-2026: toets alle foto's en video's op rechten/copyright en pas de beschrijving aan waar we dan
wel voldoen. Dit script deelt elk record van pipeline/beelden/catalogus.json (behalve `afgewezen`) in een
herkomstgroep in en geeft een oordeel:
  - in orde:  de bron mag volgens docs/AFSPRAKEN.md (VVV, VI, Delpher, jubileumboek, Gemeentearchief, besluit Dave)
              of de licentie is vrij (CC0, publiek domein) of het beeld wordt alleen ingesloten/gelinkt, en de
              vermelding die daarbij hoort staat in het record;
  - open:     niet op te lossen door de beschrijving aan te passen: herkomst of licentie onbekend, of de rechten
              liggen bij een derde (persbureau, omroep, maker). Niet zelf offline gezet: Dave beslist;
  - niet op de site: `offline` of `wacht_op_rechten`.
Zorgvuldige toets op de gegevens in de catalogus, geen juridisch advies. Alleen lezen; geen netwerk.

    python3 pipeline/beelden/rechten_toets.py
"""
import collections, json, os, re

HIER = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HIER, '..', '..')
VRIJ = re.compile(r'CC0|Publiek Domein|Rechtenvrij', re.I)

# Wat de rechtentoets van 24-12-2026 in de catalogus heeft aangepast (vaste tekst; aantallen uit die ronde).
AANGEPAST = [
    ('Nationaal Archief (Anefo e.a.)', 158, 'naam van de fotograaf uit `bron` gehaald (stond al in `fotograaf`, wordt getoond als "foto: …")'),
    ('Nationaal Archief via Wikimedia Commons', 1, '`b0136`: bron, fotograaf (Eric Koch / Anefo) en licentie CC0 apart gezet'),
    ('VVV-Venlo, archief VVV-Venlo, clubfotograaf', 79, '`toestemming` ingevuld (VVV-Venlo): ontbrak'),
    ('Voetbal International', 34, '`toestemming` ingevuld; bij 10 VI-posters de fotograaf uit `bron` naar `fotograaf`'),
    ('Delpher', 52, '`toestemming` ingevuld (toestemming via Delpher (KB), 11-12-2026): ontbrak'),
    ('Delpher', 24, '`bron_url` (link naar de krantenpagina bij de KB) gemaakt uit de identifier in `bron`'),
]

OPEN_VOORSTEL = {
    'Nationaal Archief, licentie niet vastgelegd': 'licentie per foto nakijken op nationaalarchief.nl (Anefo is meestal CC0, '
        'een deel CC BY-SA); CC0 → `toestemming` invullen, CC BY-SA → licentie in `bron`, maker in `fotograaf`, link in `bron_url`',
    'ANP (persbureau)': 'ANP-foto\'s zijn niet vrij: licentie of toestemming vragen aan ANP, of offline (besluit Dave)',
    'Wikimedia Commons, maker en licentie onbekend': 'bestandspagina op Commons opzoeken (de zoekfunctie gaf 24-12-2026 "too many '
        'requests"); bij CC BY(-SA) maker in `fotograaf`, licentie in `bron`, link in `bron_url`; anders offline',
    'Stadsarchief Venlo (films)': 'bevestigen dat de toestemming van het Gemeentearchief (niet-commercieel met bronvermelding) ook '
        'voor deze films geldt; dan `toestemming` invullen',
    'Televisie- en filmbeelden (eigen kopie)': 'besluit Dave 23-12-2026 zet ze heel op de site, maar de rechten liggen bij omroep '
        'of maker: toestemming vragen (Beeld en Geluid, omroep) of waar Beeld en Geluid dezelfde uitzending heeft alleen linken',
    'Privécollectie, herkomst onbekend': 'herkomst aanvullen (krant, programmablad, fotograaf); volgens `docs/BEELDEN.md` tijdelijk '
        'gepubliceerd. Programmabladen, kampioensplaten en krantenknipsels zonder titel: uitgever opzoeken',
    'Boekscan, titel onbekend': 'titel van het boek aanvullen; is het het jubileumboek (1978), dan geldt de toestemming van VVV \'03',
    'Krant zonder titel (niet via Delpher)': 'krant opzoeken (Delpher); dan valt het onder de Delpher-toestemming',
    'Herkomst onbekend': 'herkomst nagaan; een bron is verplicht (AFSPRAKEN)',
    'Tekenaar of maker met auteursrecht': 'kwartetspel met tekeningen van Dik Duyvensteijn: auteursrecht bij de tekenaar of zijn '
        'erven; toestemming vragen of offline',
    'Andere club': 'toestemming van PSV is niet vastgelegd: bevestigen of vervangen',
}


GROND = {
    'YouTube (ingesloten of gelinkt)': 'alleen insluiten of linken; de video blijft bij de uploader (`insluitbaar: false` = link)',
    'Delpher (krant, toestemming KB 11-12-2026)': 'toestemming via Delpher (KB), 11-12-2026; krant en datum als bron, link naar de KB',
    'VVV-Venlo (club, archief, clubfotograaf)': 'toestemming VVV-Venlo (AFSPRAKEN)',
    'Privécollectie, herkomst onbekend': 'onbekend; tijdelijk gepubliceerd volgens `docs/BEELDEN.md`',
    'Gemeentearchief Venlo': 'niet-commercieel met bronvermelding (besluit Dave 06-12-2026), link naar de bron',
    'Beeld en Geluid (gelinkt)': 'alleen gelinkt; hergebruik vraagt een licentie van Beeld en Geluid',
    'Nationaal Archief (Anefo e.a.)': 'CC0, publiek domein of rechtenvrij; fotograaf vermeld, link naar de bron',
    'Voetbal International': 'toestemming Voetbal International (AFSPRAKEN)',
    'Televisie- en filmbeelden (eigen kopie)': 'besluit Dave 23-12-2026 (heel op de site); rechten omroep/maker niet geregeld',
    'Nationaal Archief, licentie niet vastgelegd': 'onbekend (Anefo meestal CC0, niet per foto nagekeken)',
    'ANP Historisch Archief (ANP Foundation)': 'niet-commercieel met naamsvermelding, ongewijzigd (besluit Dave 24-12-2026); bevestiging ANP open',
    'Besluit Dave (los beeld)': 'publicatie op besluit Dave (notitie)',
    'Krant vóór 1940 (niet via Delpher)': 'anoniem krantenwerk van 1905: publiek domein',
    'ANP (persbureau)': 'auteursrecht ANP, geen licentie',
    'Tekenaar of maker met auteursrecht': 'auteursrecht tekenaar, geen toestemming',
    'Andere club': 'toestemming PSV niet vastgelegd',
}


def groep(b):
    """(groep, oordeel, opmerking) voor één record."""
    s, t, url = b.get('bron') or '', b.get('toestemming') or '', b.get('url') or ''
    st = b.get('status')
    if st in ('offline', 'wacht_op_rechten'):
        return ('Niet op de site (`' + st + '`)', 'niet op de site', '')
    if url:
        if 'youtu' in url: return ('YouTube (ingesloten of gelinkt)', 'in orde', 'alleen insluiten/linken; de video blijft bij de uploader')
        if 'Beeld en Geluid' in s or 'beeldengeluid' in url: return ('Beeld en Geluid (gelinkt)', 'in orde', 'alleen gelinkt')
        return ('Andere video/audio (gelinkt)', 'in orde', 'alleen gelinkt')
    if b.get('gav_id') or s.startswith('Gemeentearchief Venlo'):
        return ('Gemeentearchief Venlo', 'in orde' if t and b.get('gav_url') else 'open', 'niet-commercieel met bronvermelding (besluit Dave 06-12-2026)')
    if s.startswith('Stadsarchief Venlo'): return ('Stadsarchief Venlo (films)', 'open', '')
    if 'ANP Foundation' in s:
        return ('ANP Historisch Archief (ANP Foundation)', 'in orde', 'niet-commercieel met naamsvermelding, ongewijzigd (besluit Dave 24-12-2026); '
                'bevestiging bij ANP nog open')
    if s.startswith('ANP') and 'radiobulletin' not in s: return ('ANP (persbureau)', 'open', '')
    if b.get('na_id') or 'Nationaal Archief' in s:
        return ('Nationaal Archief (Anefo e.a.)', 'in orde', 'CC0 / publiek domein / rechtenvrij') if VRIJ.search(t) \
            else ('Nationaal Archief, licentie niet vastgelegd', 'open', '')
    if 'Delpher' in s:
        o = 'krant of datum nog aanvullen' if re.search(r'titel nog aan te vullen|krantenpagina|\(via Delpher\)$', s) and not re.search(r'\d{4}-\d{2}-\d{2}', s) else ''
        return ('Delpher (krant, toestemming KB 11-12-2026)', 'in orde' if t else 'open', o)
    if 'Voetbal International' in s: return ('Voetbal International', 'in orde' if t else 'open', '')
    if 'jubileumboek' in s.lower() or '75 jaar' in s: return ('Jubileumboek 1978', 'in orde', '')
    if s in ('VVV-Venlo', 'archief VVV-Venlo', 'VVV-Venlo (clubfotograaf)', 'clublogo'):
        return ('VVV-Venlo (club, archief, clubfotograaf)', 'in orde' if t or s == 'clublogo' else 'open', '')
    if 'besluit Dave' in (b.get('notitie') or ''): return ('Besluit Dave (los beeld)', 'in orde', 'publicatie op besluit Dave')
    if 'Wiki' in s: return ('Wikimedia Commons, maker en licentie onbekend', 'open', '')
    if s == 'PSV': return ('Andere club', 'open', '')
    if 'kwartetspel' in s: return ('Tekenaar of maker met auteursrecht', 'open', '')
    if re.search(r'Televisiebeelden|Filmbeelden|Compilatie|Sky Sports|smalfilm|^Video |Beeld & Geluid', s):
        return ('Televisie- en filmbeelden (eigen kopie)', 'open', '')
    if s.startswith('Boekscan'): return ('Boekscan, titel onbekend', 'open', '')
    if s.startswith('Limburger Koerier 1905'):
        return ('Krant vóór 1940 (niet via Delpher)', 'in orde', 'anoniem krantenwerk van 1905: publiek domein')
    if re.search(r'^Krantenknipsel, krant nog|^Venlosche Courant', s): return ('Krant zonder titel (niet via Delpher)', 'open', '')
    if re.search(r'rivécollectie|privéverzameling|plaatje|Kampioensplaat|Programmablad|programmablad|foto/kaart', s):
        return ('Privécollectie, herkomst onbekend', 'open', '')
    return ('Herkomst onbekend', 'open', '')


def main():
    C = json.load(open(os.path.join(HIER, 'catalogus.json'), encoding='utf-8'))['beelden']
    rij = [(b, *groep(b)) for b in C if b.get('status') != 'afgewezen']
    per = collections.OrderedDict()
    for b, g, o, opm in rij: per.setdefault(g, []).append((b, o, opm))
    tel = collections.Counter(o for _, _, o, _ in rij)
    R = []; w = R.append
    w('# Rechtentoets beeldbank')
    w('')
    w('Gegenereerd door `pipeline/beelden/rechten_toets.py` (rol E) uit `pipeline/beelden/catalogus.json`; niet met de hand')
    w('bewerken. Opdracht Dave 24-12-2026: alle foto\'s en video\'s toetsen op rechten en de beschrijving aanpassen waar we dan')
    w('wel voldoen. **Dit is een zorgvuldige toets op de gegevens in de catalogus, geen juridisch advies.**')
    w('')
    w('Getoetst tegen `docs/AFSPRAKEN.md` (*Inhoud en media*: publiceren met toestemming van VVV-Venlo, Voetbal International,')
    w('Delpher, het jubileumboek, het Gemeentearchief Venlo of een besluit van Dave; bron verplicht) en tegen de licentie:')
    w('CC0 en publiek domein vragen niets (vermelding is netjes), CC BY / CC BY-SA vragen maker, licentie en link, YouTube en')
    w('Beeld en Geluid worden alleen ingesloten of gelinkt. De site toont bij elk beeld `bron`, `fotograaf` ("foto: …") en de')
    w('link naar het origineel (`bron_url`, `gav_url`, `na_url`).')
    w('')
    w(f'**Totaal** {len(rij)} records (zonder `afgewezen`): in orde {tel["in orde"]}, open {tel["open"]}, '
      f'niet op de site {tel["niet op de site"]}.')
    w('')
    w('## Per groep')
    w('')
    w('| Groep | Aantal | In orde | Open | Licentie / grond |')
    w('|---|---|---|---|---|')
    for g, l in sorted(per.items(), key=lambda x: -len(x[1])):
        c = collections.Counter(o for _, o, _ in l)
        w(f"| {g} | {len(l)} | {c['in orde']} | {c['open']} | {GROND.get(g, '')} |")
    w('')
    w('## Aangepast in de catalogus (24-12-2026)')
    w('')
    w('| Groep | Records | Wat |')
    w('|---|---|---|')
    for g, n, wat in AANGEPAST: w(f'| {g} | {n} | {wat} |')
    w('')
    w('## Open: voor Dave')
    w('')
    w('Niet zelf offline gezet. Per groep de reden en een voorstel; daaronder de records.')
    w('')
    for g, l in sorted(per.items(), key=lambda x: -len(x[1])):
        op = [b for b, o, _ in l if o == 'open']
        if not op: continue
        w(f'### {g} ({len(op)})')
        w('')
        w(f'Voorstel: {OPEN_VOORSTEL.get(g, "herkomst en rechten nagaan")}.')
        w('')
        bronnen = collections.Counter(re.sub(r'\d', '#', b.get('bron') or '?') for b in op)
        for s, n in bronnen.most_common(6): w(f'- {n}× {s}')
        w('')
        w('Records: ' + ', '.join(f'`{b["id"]}`' for b in op))
        w('')
    aanvul = [b for b, g, o, opm in rij if opm == 'krant of datum nog aanvullen']
    if aanvul:
        w(f'## In orde, maar krant of datum nog aanvullen ({len(aanvul)})')
        w('')
        w('Delpher vraagt krant en datum als bron; bij deze records ontbreekt de titel of de datum.')
        w('')
        w(', '.join(f'`{b["id"]}`' for b in aanvul))
        w('')
    uit = os.path.join(ROOT, 'docs', 'RECHTEN.md')
    open(uit, 'w', encoding='utf-8').write('\n'.join(R))
    print(f'{uit}: {len(rij)} records; ' + ', '.join(f'{k} {v}' for k, v in tel.items()))


if __name__ == '__main__':
    main()
