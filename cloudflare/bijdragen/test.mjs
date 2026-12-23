// Test van het bijdragenformulier zonder Cloudflare: map.txt-opbouw, validatie, CORS, mail.
// Draait in scripts/tests.sh. De map.txt wordt ook door pipeline/verwerk_inbox.lees_txt gelezen (zie test_inbox_formulier.py).
import assert from 'node:assert/strict';
import { writeFileSync } from 'node:fs';
import {
  controleerVelden, controleerBestanden, veiligeNaam, mapNaam, maakMapTxt, maakInzending,
  toegestaan, maakMail, mailTekst, eenRegel, MAX_PER_BESTAND, DEELGROOTTE, aantalDelen, deelGrootte, controleerDelen,
  maakToken, tokenOk, geldigeId,
} from './lib.js';
const MB = 1024 * 1024;

let n = 0;
const t = async (naam, f) => { await f(); n++; };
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
  const f = (naam, grootte) => ({ naam, grootte });
  const ok = controleerBestanden([f('a.JPG', 10), f('b.pdf', 10), f('c.mov', 120 * MB), f('a.jpg', 5)]);
  assert.equal(ok.fout, undefined);
  assert.deepEqual(ok.bestanden.map((x) => [x.naam, x.delen]), [['a.jpg', 1], ['b.pdf', 1], ['c.mov', 3], ['a-2.jpg', 1]]);
  assert.match(controleerBestanden([f('a.exe', 10)]).fout, /niet toegestaan/);
  assert.match(controleerBestanden([f('a.jpg', 0)]).fout, /leeg/);
  assert.match(controleerBestanden([f('a.mp4', MAX_PER_BESTAND + 1)]).fout, /2 GB/);
  assert.match(controleerBestanden(Array.from({ length: 21 }, (_, i) => f(`${i}.jpg`, 1))).fout, /20 bestanden/);
  assert.match(controleerBestanden(Array.from({ length: 3 }, (_, i) => f(`${i}.mp4`, 2000 * MB))).fout, /5 GB/);
  assert.deepEqual(controleerBestanden([]), { bestanden: [] });
});
t('stukken', () => {
  assert.equal(aantalDelen(1), 1);
  assert.equal(aantalDelen(DEELGROOTTE), 1);
  assert.equal(aantalDelen(DEELGROOTTE + 1), 2);
  assert.equal(deelGrootte(120 * MB, 1), DEELGROOTTE);
  assert.equal(deelGrootte(120 * MB, 3), 20 * MB);
  assert.equal(deelGrootte(120 * MB, 4), -1);
  const bs = [{ naam: 'a.mp4', origineel: 'a.mp4', delen: 2 }];
  assert.ok(controleerDelen(bs, { 'a.mp4': [{ nr: 2, etag: 'y' }, { nr: 1, etag: 'x' }] }).delen['a.mp4'][0].etag === 'x');
  assert.match(controleerDelen(bs, { 'a.mp4': [{ nr: 1, etag: 'x' }] }).fout, /Niet alle stukken/);
  assert.match(controleerDelen(bs, { 'a.mp4': [{ nr: 1, etag: 'x' }, { nr: 1, etag: 'x' }] }).fout, /Niet alle stukken/);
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
await t('upload-token', async () => {
  const id = 'inzending-20261223-090507-a1b2c3';
  const tk = await maakToken(id, 'geheim', 1000);
  assert.ok(await tokenOk(tk, id, 'geheim', 1000 + 6 * 3600 - 1));
  assert.ok(!(await tokenOk(tk, id, 'geheim', 1000 + 6 * 3600 + 1)), 'verlopen');
  assert.ok(!(await tokenOk(tk, id.replace('a1b2c3', 'ffffff'), 'geheim', 1000)), 'andere inzending');
  assert.ok(!(await tokenOk(tk, id, 'ander-geheim', 1000)), 'andere sleutel');
  assert.ok(!(await tokenOk(tk.replace(/\.\d+\./, '.99999999999.'), id, 'geheim', 1000)), 'verlengd');
  assert.ok(geldigeId(id) && !geldigeId('../x') && !geldigeId('inzending-1-2-zz'));
});
await t('worker: start, deel, klaar, afbreken (nagemaakte R2 en mail)', worker);

async function worker() {
  // worker.js laden zonder Cloudflare: 'cloudflare:email' vervangen door een stub
  const { readFileSync, mkdtempSync } = await import('node:fs');
  const { tmpdir } = await import('node:os');
  const { join } = await import('node:path');
  const { pathToFileURL } = await import('node:url');
  const hier = new URL('.', import.meta.url);
  const bron = readFileSync(new URL('worker.js', hier), 'utf8')
    .replace("import { EmailMessage } from 'cloudflare:email';", 'class EmailMessage { constructor(f, t, r) { this.from = f; this.to = t; this.raw = r; } }')
    .replace("from './lib.js'", `from '${new URL('lib.js', hier).href}'`);
  const pad = join(mkdtempSync(join(tmpdir(), 'bijdragen-')), 'worker.mjs');
  writeFileSync(pad, bron);
  const W = (await import(pathToFileURL(pad).href)).default;

  const obj = new Map(), mails = [];
  let volg = 0;
  const R2 = {
    async put(k, v) { obj.set(k, typeof v === 'string' ? v : '(stream)'); },
    async get(k) { return obj.has(k) ? { text: async () => obj.get(k) } : null; },
    async list({ prefix }) { return { objects: [...obj.keys()].filter((k) => k.startsWith(prefix)).map((key) => ({ key })) }; },
    async delete(ks) { for (const k of [].concat(ks)) obj.delete(k); },
    async createMultipartUpload(key) { return { key, uploadId: `u${++volg}` }; },
    resumeMultipartUpload(key, uploadId) {
      return {
        async uploadPart(nr) { return { partNumber: nr, etag: `${uploadId}-${nr}` }; },
        async complete(delen) { obj.set(key, `(${delen.length} stukken)`); },
        async abort() {},
      };
    },
  };
  const env = { TOEGESTANE_ORIGINS: 'https://goodoldvenlo.nl', TURNSTILE_SECRET: 's', UPLOAD_SLEUTEL: 'k',
    MELDING_AAN: 'Info@Good-Old.nl', MELDING_VAN: 'bijdragen@goodoldvenlo.nl', ORIGINELEN: R2,
    MELDING: { async send(m) { mails.push(m); } } };
  globalThis.fetch = async (u, o) => ({ json: async () => ({ success: o.body.get('response') === 'goed' }) });
  const O = 'https://goodoldvenlo.nl';
  const req = async (methode, pad, body, kop = {}) => {
    const r = await W.fetch(new Request(`https://w.test${pad}`, { method: methode, body,
      headers: { Origin: O, 'Content-Type': 'application/json', ...kop } }), env);
    return [r.status, await r.json(), r];
  };
  const velden = { naam: 'Jan Jansen', email: 'jan@example.nl', bericht: 'Video van 1959', toestemming: 'ja' };

  let [st, j] = await req('POST', '/start', JSON.stringify({ ...velden, 'cf-turnstile-response': 'fout', bestanden: [] }));
  assert.equal(st, 400); assert.match(j.fout, /spam/);
  [st, j, ] = await req('POST', '/start', JSON.stringify({ ...velden, 'cf-turnstile-response': 'goed',
    bestanden: [{ naam: 'Film 1959.mov', grootte: 120 * MB }, { naam: 'foto.jpg', grootte: 1000 }] }));
  assert.equal(st, 200); assert.equal(j.uploads.length, 2); assert.equal(j.deelgrootte, DEELGROOTTE);
  const { id, token } = j;
  assert.ok(obj.get(`inbox/${id}/map.txt`).includes('Bron: inzending via bijdragenformulier, Jan Jansen'));
  assert.equal(JSON.parse(obj.get(`inbox/${id}/inzending.json`)).status, 'bezig');
  const [u1, u2] = j.uploads;
  assert.equal(u1.bestand, 'Film-1959.mov'); assert.equal(u1.delen, 3);
  const put = (u, nr, n, tk = token) => req('PUT', `/deel?id=${id}&bestand=${encodeURIComponent(u.bestand)}&uploadId=${u.uploadId}&nr=${nr}&token=${encodeURIComponent(tk)}`,
    new Uint8Array(n), { 'Content-Type': 'application/octet-stream' });
  [st, j] = await put(u1, 1, 10); assert.equal(st, 400, 'verkeerde grootte');
  [st, j] = await put(u1, 1, 1, token.replace(/.$/, 'x')); assert.equal(st, 403, 'vals token');
  const delen = { [u1.bestand]: [], [u2.bestand]: [] };
  for (const [nr, n] of [[1, DEELGROOTTE], [2, DEELGROOTTE], [3, 20 * MB]]) {
    [st, j] = await put(u1, nr, n); assert.equal(st, 200); delen[u1.bestand].push({ nr, etag: j.etag });
  }
  [st, j] = await req('POST', '/klaar', JSON.stringify({ id, token, delen })); assert.equal(st, 400, 'foto.jpg mist');
  assert.equal(mails.length, 0);
  [st, j] = await put(u2, 1, 1000); delen[u2.bestand].push({ nr: 1, etag: j.etag });
  [st, j] = await req('POST', '/klaar', JSON.stringify({ id, token, delen }));
  assert.equal(st, 200); assert.equal(j.id, id);
  assert.equal(obj.get(`inbox/${id}/Film-1959.mov`), '(3 stukken)');
  assert.equal(JSON.parse(obj.get(`inbox/${id}/inzending.json`)).status, 'klaar');
  assert.equal(mails.length, 1); assert.equal(mails[0].to, 'Info@Good-Old.nl');
  [st, j] = await req('POST', '/klaar', JSON.stringify({ id, token, delen })); assert.equal(st, 200, 'tweede keer klaar');
  assert.equal(mails.length, 1);
  [st] = await put(u1, 1, DEELGROOTTE); assert.equal(st, 404, 'na klaar geen stukken meer');

  // zonder bestanden: /start + /klaar
  [st, j] = await req('POST', '/start', JSON.stringify({ ...velden, 'cf-turnstile-response': 'goed' }));
  assert.equal(st, 200); assert.deepEqual(j.uploads, []);
  [st] = await req('POST', '/klaar', JSON.stringify({ id: j.id, token: j.token, delen: {} })); assert.equal(st, 200);
  assert.equal(mails.length, 2);

  // afbreken: map weer leeg
  [st, j] = await req('POST', '/start', JSON.stringify({ ...velden, 'cf-turnstile-response': 'goed', bestanden: [{ naam: 'x.mp4', grootte: 9 }] }));
  const id3 = j.id;
  [st] = await req('POST', '/afbreken', JSON.stringify({ id: id3, token: j.token })); assert.equal(st, 200);
  assert.equal([...obj.keys()].filter((k) => k.startsWith(`inbox/${id3}/`)).length, 0);

  // honeypot, CORS, onbekend adres
  [st, j] = await req('POST', '/start', JSON.stringify({ ...velden, website: 'spam' })); assert.equal(st, 200); assert.equal(j.uploads.length, 0);
  const r = await W.fetch(new Request('https://w.test/start', { method: 'POST', headers: { Origin: 'https://evil.example' }, body: '{}' }), env);
  assert.equal(r.status, 403);
  [st] = await req('POST', '/', '{}'); assert.equal(st, 404);
}

if (process.argv[2]) writeFileSync(process.argv[2], txt);   // voor de Python-kant van de test
console.log(`bijdragen: ${n}/${n} goed`);
