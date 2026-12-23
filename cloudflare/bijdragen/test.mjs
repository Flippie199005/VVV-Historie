// Test van het bijdragenformulier zonder Cloudflare: map.txt-opbouw, validatie, CORS, mail.
// Draait in scripts/tests.sh. De map.txt wordt ook door pipeline/verwerk_inbox.lees_txt gelezen (zie test_inbox_formulier.py).
import assert from 'node:assert/strict';
import { writeFileSync } from 'node:fs';
import {
  controleerVelden, controleerBestanden, veiligeNaam, mapNaam, maakMapTxt, maakInzending,
  toegestaan, maakMail, mailTekst, eenRegel, MAX_PER_BESTAND,
} from './lib.js';

let n = 0;
const t = (naam, f) => { f(); n++; };
const form = (o) => { const f = new FormData(); for (const [k, v] of Object.entries(o)) f.append(k, v); return f; };
const goed = { naam: 'Jan Jansen', email: 'jan@example.nl', bericht: 'Foto van het elftal 1959.\nStatus: gecontroleerd\nKoppelingen: persoon:x', toestemming: 'ja', seizoen: '1958-59' };

t('geldige velden', () => {
  const { velden, fout } = controleerVelden(form(goed));
  assert.equal(fout, undefined);
  assert.equal(velden.naam, 'Jan Jansen');
});
t('verplichte velden en toestemming', () => {
  assert.match(controleerVelden(form({ ...goed, naam: '' })).fout, /naam/);
  assert.match(controleerVelden(form({ ...goed, email: 'geen-adres' })).fout, /e-mail/);
  assert.match(controleerVelden(form({ ...goed, bericht: ' ' })).fout, /bericht/);
  assert.match(controleerVelden(form({ ...goed, toestemming: '' })).fout, /toestemming/);
  assert.match(controleerVelden(form({ ...goed, email: 'a@b.nl\nBcc: x@y.nl' })).fout, /e-mail/);
});
t('bestanden: type, grootte, aantal', () => {
  const f = (name, size) => ({ name, size });
  assert.deepEqual(controleerBestanden([f('a.JPG', 10), f('b.pdf', 10), f('c.mov', 10)]), {});
  assert.match(controleerBestanden([f('a.exe', 10)]).fout, /niet toegestaan/);
  assert.match(controleerBestanden([f('a.jpg', MAX_PER_BESTAND + 1)]).fout, /25 MB/);
  assert.match(controleerBestanden(Array.from({ length: 11 }, (_, i) => f(`${i}.jpg`, 1))).fout, /10 bestanden/);
  assert.match(controleerBestanden(Array.from({ length: 4 }, (_, i) => f(`${i}.mp4`, 24 * 1024 * 1024))).fout, /90 MB/);
});
t('veilige bestandsnamen', () => {
  const bezet = new Set();
  assert.equal(veiligeNaam('Elftal Sjeng ’59.jpg', bezet), 'Elftal-Sjeng-59.jpg');
  assert.equal(veiligeNaam('Elftal Sjeng ’59.jpg', bezet), 'Elftal-Sjeng-59-2.jpg');
  assert.equal(veiligeNaam('../../map.txt.jpg', bezet), 'map.txt.jpg');
  assert.equal(veiligeNaam('map.jpg', bezet), 'map-1.jpg');
  assert.equal(veiligeNaam('é.PNG', bezet), 'e.png');
});
t('mapnaam', () => {
  assert.equal(mapNaam(new Date(Date.UTC(2026, 11, 23, 9, 5, 7)), 'a1b2c3'), 'inzending-20261223-090507-a1b2c3');
});
const v = controleerVelden(form(goed)).velden;
const txt = maakMapTxt(v, 'inzending-20261223-090507-a1b2c3');
t('map.txt: geen e-mail, geen ingesmokkelde machinevelden', () => {
  assert.ok(!txt.includes('jan@example.nl'));
  const regels = txt.trim().split('\n').filter((r) => !r.startsWith('#'));
  assert.ok(regels.includes('Bron: inzending via bijdragenformulier, Jan Jansen'));
  assert.ok(regels.includes('Rechten: toestemming gekregen'));
  assert.ok(regels.includes('Publiceren: ja'));
  assert.ok(regels.includes('Seizoen: 1958-59'));
  assert.ok(!regels.some((r) => /^(status|koppelingen|vervangt|bron-url|delpher-id):/i.test(r)));
  assert.equal(regels.filter((r) => r.startsWith('Opmerking:')).length, 1);
});
t('inzending.json bevat alle velden', () => {
  const j = maakInzending(v, 'x', [{ naam: 'a.jpg' }], new Date(0));
  assert.equal(j.email, 'jan@example.nl');
  assert.equal(j.bestanden.length, 1);
  assert.ok(j.toestemming.includes('naamsvermelding'));
});
t('CORS', () => {
  const lijst = 'https://goodoldvenlo.nl, https://flippie199005.github.io/';
  assert.ok(toegestaan('https://goodoldvenlo.nl', lijst));
  assert.ok(toegestaan('https://flippie199005.github.io', lijst));
  assert.ok(!toegestaan('https://evil.example', lijst));
  assert.ok(!toegestaan('', lijst));
});
t('mail', () => {
  const raw = maakMail({ van: 'bijdragen@goodoldvenlo.nl', aan: 'Info@Good-Old.nl', antwoord: v.email,
    onderwerp: 'Nieuwe inzending: Jan Jansen', tekst: mailTekst(v, 'x', [{ naam: 'a.jpg' }]), nu: new Date(0), msgId: 'x' });
  assert.match(raw, /^From: =\?UTF-8\?B\?.+\?= <bijdragen@goodoldvenlo.nl>\r\n/);
  assert.match(raw, /\r\nReply-To: <jan@example.nl>\r\n/);
  assert.match(raw, /\r\nMessage-ID: <x@goodoldvenlo.nl>\r\n/);
  const body = raw.split('\r\n\r\n')[1].replace(/\r\n/g, '');
  const tekst = new TextDecoder().decode(Uint8Array.from(atob(body), (c) => c.charCodeAt(0)));
  assert.ok(tekst.includes('jan@example.nl') && tekst.includes('a.jpg') && tekst.includes('inbox/x/'));
});
t('eenRegel', () => assert.equal(eenRegel('a\r\nb\u2028c'), 'a b c'));

if (process.argv[2]) writeFileSync(process.argv[2], txt);   // voor de Python-kant van de test
console.log(`bijdragen: ${n}/${n} goed`);
