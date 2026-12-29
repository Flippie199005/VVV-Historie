#!/usr/bin/env bash
# Draait alle testscripts (ook in pages.yml). Stopt met een foutmelding zodra er één faalt.
# Vereist: node en `cd pipeline && npm ci` (jsdom).
set -u
cd "$(dirname "$0")/../pipeline"
fout=0
echo "== test_club.py (clubverslag, geen netwerk)"
python3 test_club.py || fout=1
echo "== test_bronnen.py (gezag, twee-bronnenregel, waarnemingen; geen netwerk)"
python3 test_bronnen.py > /tmp/test_bronnen.log 2>&1 || { grep "^FOUT" /tmp/test_bronnen.log; fout=1; }
tail -1 /tmp/test_bronnen.log
echo "== test_dekking.py (doelpunten per doelpunt gedekt door een andere bron dan het clubarchief; geen netwerk)"
python3 test_dekking.py > /tmp/test_dekking.log 2>&1 || { grep "^FOUT" /tmp/test_dekking.log; fout=1; }
tail -1 /tmp/test_dekking.log
echo "== test_stats.py (afgeleide waarden, geen netwerk)"
python3 test_stats.py > /tmp/test_stats.log 2>&1 || { grep "^FOUT" /tmp/test_stats.log; fout=1; }
tail -1 /tmp/test_stats.log
echo "== test_stand.py (stand uit ESPN + Wikipedia, beheerlaag; geen netwerk)"
python3 test_stand.py > /tmp/test_stand.log 2>&1 || { grep "^FOUT" /tmp/test_stand.log; fout=1; }
tail -1 /tmp/test_stand.log
echo "== test_besloten.py (besloten oefenduels uit Wikipedia; geen netwerk)"
python3 test_besloten.py > /tmp/test_besloten.log 2>&1 || { grep "^FOUT" /tmp/test_besloten.log; fout=1; }
tail -1 /tmp/test_besloten.log
echo "== test_doelpuntenmakers.py (doelpuntenmakers zonder minuten, geen letterlijke tekst)"
python3 test_doelpuntenmakers.py > /tmp/test_doelpuntenmakers.log 2>&1 || { grep "^FOUT" /tmp/test_doelpuntenmakers.log; fout=1; }
tail -1 /tmp/test_doelpuntenmakers.log
echo "== test_oefenduels.py (oefenduels uit de Wikipedia-oefentabel; geen netwerk)"
python3 test_oefenduels.py > /tmp/test_oefenduels.log 2>&1 || { grep "^FOUT" /tmp/test_oefenduels.log; fout=1; }
tail -1 /tmp/test_oefenduels.log
echo "== test_controle_va.py (controleronde voetbalarchieven.nl; geen netwerk)"
python3 test_controle_va.py > /tmp/test_controle_va.log 2>&1 || { grep "^FOUT" /tmp/test_controle_va.log; fout=1; }
tail -1 /tmp/test_controle_va.log
echo "== test_overlijden.py (onvolledige sterfdatum, dj; geen netwerk)"
python3 test_overlijden.py > /tmp/test_overlijden.log 2>&1 || { grep "^FOUT" /tmp/test_overlijden.log; fout=1; }
tail -1 /tmp/test_overlijden.log
echo "== test_publicatie.py (interne opmerkingen uit de gepubliceerde tekst; geen netwerk)"
python3 test_publicatie.py > /tmp/test_publicatie.log 2>&1 || { grep "^FOUT" /tmp/test_publicatie.log; fout=1; }
tail -1 /tmp/test_publicatie.log
echo "== cloudflare/bijdragen (bijdragenformulier: validatie, map.txt, mail; geen netwerk)"
node ../cloudflare/bijdragen/test.mjs /tmp/bijdragen_map.txt || fout=1
python3 ../cloudflare/bijdragen/test_inbox.py /tmp/bijdragen_map.txt || fout=1
echo "== test_claude.js (de site: alle routes laden, telregels in de weergave)"
node test_claude.js > /tmp/test_claude.log 2>&1 || { tail -25 /tmp/test_claude.log; fout=1; }
tail -1 /tmp/test_claude.log
exit $fout
