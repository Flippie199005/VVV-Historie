// Pure hulpfuncties van het bijdragenformulier (zonder Cloudflare-afhankelijkheden, getest met test.mjs).
// worker.js gebruikt ze; het formaat van map.txt volgt pipeline/verwerk_inbox.py en docs/foto-sjabloon.txt.

// Grote bestanden gaan in stukken (R2-multipart via de binding): één Worker-verzoek is max. 100 MB.
const MB = 1024 * 1024;
export const MAX_BESTANDEN = 20;
export const MAX_PER_BESTAND = 2048 * MB;          // 2 GB
export const MAX_TOTAAL = 5120 * MB;               // 5 GB
export const DEELGROOTTE = 50 * MB;                // elk stuk behalve het laatste precies zo groot (R2: min. 5 MB, gelijk)
export const TOKEN_GELDIG = 6 * 3600;              // upload-token: 6 uur, gebonden aan de inzending
export const TOEGESTAAN = {
  '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp',
  '.tif': 'image/tiff', '.tiff': 'image/tiff', '.pdf': 'application/pdf',
  '.mp4': 'video/mp4', '.mov': 'video/quicktime',
};
const MAX_TEKST = { naam: 100, email: 200, bericht: 5000, wedstrijd: 200, seizoen: 50, persoon: 300 };

// Eén regel, zonder stuurtekens: zo kan een inzender geen eigen 'Status:'- of 'Koppelingen:'-regel in map.txt zetten.
export function eenRegel(t, max = 300) {
  return String(t ?? '').replace(/[\u0000-\u001f\u007f\u2028\u2029]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, max);
}

export function geldigEmail(e) {
  return /^[^\s@<>()",;:]+@[^\s@<>()",;:]+\.[a-z]{2,}$/i.test(e);
}

export function extensie(naam) {
  const m = /\.[a-z0-9]+$/i.exec(naam || '');
  return m ? m[0].toLowerCase() : '';
}

// Veilige bestandsnaam binnen de inboxmap; dubbele namen krijgen -2, -3, …
export function veiligeNaam(naam, bezet) {
  const ext = extensie(naam);
  let stam = String(naam || '').slice(0, -ext.length || undefined).normalize('NFKD').replace(/[\u0300-\u036f]/g, '')
    .replace(/[^A-Za-z0-9._-]+/g, '-').replace(/^[-.]+|[-.]+$/g, '').slice(0, 80) || 'bestand';
  if (stam.toLowerCase() === 'map' || stam.toLowerCase() === 'inzending') stam += '-1';
  let kandidaat = stam + ext, i = 2;
  while (bezet.has(kandidaat.toLowerCase())) kandidaat = `${stam}-${i++}${ext}`;
  bezet.add(kandidaat.toLowerCase());
  return kandidaat;
}

// Map in de inbox: inzending-JJJJMMDD-HHMMSS-<kort-id> (UTC)
export function mapNaam(nu, kortId) {
  const p = (n) => String(n).padStart(2, '0');
  const d = `${nu.getUTCFullYear()}${p(nu.getUTCMonth() + 1)}${p(nu.getUTCDate())}`;
  const t = `${p(nu.getUTCHours())}${p(nu.getUTCMinutes())}${p(nu.getUTCSeconds())}`;
  return `inzending-${d}-${t}-${kortId}`;
}

// Controleert de formuliervelden. Geeft {velden} of {fout}.
// form: FormData of een gewoon object (JSON van /start).
export function controleerVelden(form) {
  const get = (k) => (typeof form?.get === 'function' ? form.get(k) : form?.[k]);
  const v = {};
  for (const k of Object.keys(MAX_TEKST)) {
    v[k] = k === 'bericht' ? String(get(k) ?? '').replace(/\r/g, '').trim().slice(0, MAX_TEKST[k])
                           : eenRegel(get(k), MAX_TEKST[k]);
  }
  if (!v.naam) return { fout: 'Vul je naam in.' };
  if (!geldigEmail(v.email)) return { fout: 'Vul een geldig e-mailadres in.' };
  if (!v.bericht) return { fout: 'Schrijf een kort bericht: wat stuur je in?' };
  const ok = String(get('toestemming') ?? '').toLowerCase();
  if (!['ja', 'on', 'true', '1'].includes(ok)) return { fout: 'Geef toestemming voor gebruik op de site, anders kunnen we de inzending niet verwerken.' };
  return { velden: v };
}

// Controleert de lijst bestanden van /start: [{naam, grootte, type}]. Geeft {fout} of {bestanden} met veilige namen en aantal delen.
export function controleerBestanden(lijst) {
  if (!Array.isArray(lijst)) return { fout: 'De lijst met bestanden ontbreekt.' };
  if (lijst.length > MAX_BESTANDEN) return { fout: `Maximaal ${MAX_BESTANDEN} bestanden per inzending.` };
  let totaal = 0;
  const bezet = new Set(), uit = [];
  for (const b of lijst) {
    const origineel = eenRegel(b?.naam, 200), grootte = Number(b?.grootte);
    const ext = extensie(origineel);
    if (!TOEGESTAAN[ext]) return { fout: `Bestandstype niet toegestaan: ${origineel || '(zonder naam)'}. Toegestaan: jpg, png, webp, tif, pdf, mp4, mov.` };
    if (!Number.isSafeInteger(grootte) || grootte <= 0) return { fout: `${origineel} is leeg of de grootte ontbreekt.` };
    if (grootte > MAX_PER_BESTAND) return { fout: `${origineel} is groter dan 2 GB.` };
    totaal += grootte;
    uit.push({ naam: veiligeNaam(origineel, bezet), origineel, grootte, type: TOEGESTAAN[ext], delen: aantalDelen(grootte) });
  }
  if (totaal > MAX_TOTAAL) return { fout: 'De bestanden samen zijn groter dan 5 GB. Stuur ze in delen.' };
  return { bestanden: uit };
}

export const aantalDelen = (grootte, deel = DEELGROOTTE) => Math.max(1, Math.ceil(grootte / deel));

// Verwachte grootte van stuk nr (1-based) van een bestand.
export function deelGrootte(grootte, nr, deel = DEELGROOTTE) {
  const n = aantalDelen(grootte, deel);
  if (!Number.isInteger(nr) || nr < 1 || nr > n) return -1;
  return nr < n ? deel : grootte - deel * (n - 1);
}

// Controleert de stukken van /klaar: per bestand alle nummers 1..n precies één keer, met een etag.
export function controleerDelen(bestanden, delen) {
  const uit = {};
  for (const b of bestanden) {
    const l = (delen && delen[b.naam]) || [];
    const nrs = l.map((d) => d?.nr).sort((a, c) => a - c);
    if (l.length !== b.delen || nrs.some((x, i) => x !== i + 1) || l.some((d) => !d?.etag || typeof d.etag !== 'string'))
      return { fout: `Niet alle stukken van ${b.origineel} zijn aangekomen. Probeer het opnieuw.` };
    uit[b.naam] = l.map((d) => ({ partNumber: d.nr, etag: d.etag })).sort((a, c) => a.partNumber - c.partNumber);
  }
  return { delen: uit };
}

const b64url = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
async function hmac(sleutel, tekst) {
  const k = await crypto.subtle.importKey('raw', new TextEncoder().encode(sleutel), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return b64url(await crypto.subtle.sign('HMAC', k, new TextEncoder().encode(tekst)));
}

// Upload-token: "<id>.<verloopt (unix s)>.<HMAC-SHA256>", alleen geldig voor deze inzending.
export async function maakToken(id, sleutel, nuSec, geldig = TOKEN_GELDIG) {
  if (!sleutel) throw new Error('UPLOAD_SLEUTEL ontbreekt');
  const exp = nuSec + geldig;
  return `${id}.${exp}.${await hmac(sleutel, `${id}.${exp}`)}`;
}

export async function tokenOk(token, id, sleutel, nuSec) {
  if (!sleutel || typeof token !== 'string') return false;
  const m = /^(.+)\.(\d+)\.([A-Za-z0-9_-]+)$/.exec(token);
  if (!m || m[1] !== id || Number(m[2]) < nuSec) return false;
  const verwacht = await hmac(sleutel, `${m[1]}.${m[2]}`);
  if (verwacht.length !== m[3].length) return false;
  let verschil = 0;
  for (let i = 0; i < verwacht.length; i++) verschil |= verwacht.charCodeAt(i) ^ m[3].charCodeAt(i);
  return verschil === 0;
}

export const geldigeId = (id) => /^inzending-\d{8}-\d{6}-[0-9a-f]{6}$/.test(String(id || ''));

// map.txt voor pipeline/verwerk_inbox.py. GEEN e-mailadres: alle velden gaan als `aanlevering` mee naar de catalogus.
// Geen Status-regel: de beelden komen binnen als 'te_beschrijven' en Claude beschrijft ze.
// Het bericht staat als Opmerking (één regel); het bijschrift schrijft Claude zelf.
export function maakMapTxt(v, map) {
  const r = [
    `# Inzending via het bijdragenformulier (${map}). Persoonsgegevens staan alleen in inzending.json.`,
    `Bron: inzending via bijdragenformulier, ${v.naam}`,
    'Rechten: toestemming gekregen',
    'Publiceren: ja',
  ];
  if (v.seizoen) r.push(`Seizoen: ${v.seizoen}`);
  if (v.wedstrijd) r.push(`Wedstrijd: ${v.wedstrijd}`);
  if (v.persoon) r.push(`Personen: ${v.persoon}`);
  r.push(`Opmerking: ${eenRegel(v.bericht, 5000)}`);
  return r.join('\n') + '\n';
}

export function maakInzending(v, map, bestanden, nu, meta = {}) {
  return {
    id: map, ontvangen: nu.toISOString(),
    naam: v.naam, email: v.email, bericht: v.bericht,
    wedstrijd: v.wedstrijd || null, seizoen: v.seizoen || null, persoon: v.persoon || null,
    toestemming: 'ik geef toestemming dit materiaal met naamsvermelding op de site te gebruiken; ik heb de rechten of weet van wie ze zijn',
    bestanden, ...meta,
  };
}

// Toegestane herkomst (CORS). origins: komma-gescheiden lijst uit TOEGESTANE_ORIGINS.
export function toegestaan(origin, origins) {
  const lijst = String(origins || '').split(',').map((s) => s.trim().replace(/\/+$/, '')).filter(Boolean);
  return !!origin && lijst.includes(origin);
}

const b64 = (s) => {
  const bytes = new TextEncoder().encode(s);
  let bin = '';
  for (const x of bytes) bin += String.fromCharCode(x);
  return btoa(bin);
};
const kop = (s) => `=?UTF-8?B?${b64(s)}?=`;

// Ruwe MIME-mail (UTF-8, base64) voor de send_email-binding, zonder externe pakketten.
export function maakMail({ van, aan, antwoord, onderwerp, tekst, nu, msgId }) {
  const body = b64(tekst).replace(/.{76}/g, '$&\r\n');
  const regels = [
    `From: ${kop('Bijdragen VVV-historie')} <${van}>`,
    `To: <${aan}>`,
    antwoord && geldigEmail(antwoord) ? `Reply-To: <${antwoord}>` : null,
    `Subject: ${kop(onderwerp)}`,
    `Date: ${nu.toUTCString().replace('GMT', '+0000')}`,
    `Message-ID: <${msgId}@${van.split('@')[1]}>`,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: base64',
    '',
    body,
  ].filter((x) => x !== null);
  return regels.join('\r\n');
}

const mb = (n) => (n >= 1024 * 1024 ? `${(n / 1024 / 1024).toFixed(1).replace('.', ',')} MB` : `${Math.ceil((n || 0) / 1024)} kB`);

export function mailTekst(v, map, bestanden) {
  return [
    'Nieuwe inzending via het bijdragenformulier.',
    '',
    `Naam:     ${v.naam}`,
    `E-mail:   ${v.email}`,
    v.seizoen ? `Seizoen:  ${v.seizoen}` : null,
    v.wedstrijd ? `Wedstrijd: ${v.wedstrijd}` : null,
    v.persoon ? `Persoon:  ${v.persoon}` : null,
    '',
    'Bericht:',
    v.bericht,
    '',
    `Bestanden (${bestanden.length}): ${bestanden.length ? bestanden.map((b) => `${b.naam} (${mb(b.grootte)})`).join(', ') : 'geen'}`,
    `Inboxmap: inbox/${map}/ (bucket vvv-historie-orginelen)`,
    '',
    'Toestemming gegeven voor gebruik met naamsvermelding. De beeldbank verwerkt de map bij de volgende inboxronde.',
  ].filter((x) => x !== null).join('\n');
}
