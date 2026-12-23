// Pure hulpfuncties van het bijdragenformulier (zonder Cloudflare-afhankelijkheden, getest met test.mjs).
// worker.js gebruikt ze; het formaat van map.txt volgt pipeline/verwerk_inbox.py en docs/foto-sjabloon.txt.

export const MAX_BESTANDEN = 10;
export const MAX_PER_BESTAND = 25 * 1024 * 1024;   // 25 MB
export const MAX_TOTAAL = 90 * 1024 * 1024;        // 90 MB (Workers nemen max. 100 MB per verzoek aan)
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
export function controleerVelden(form) {
  const v = {};
  for (const k of Object.keys(MAX_TEKST)) {
    v[k] = k === 'bericht' ? String(form.get(k) ?? '').replace(/\r/g, '').trim().slice(0, MAX_TEKST[k])
                           : eenRegel(form.get(k), MAX_TEKST[k]);
  }
  if (!v.naam) return { fout: 'Vul je naam in.' };
  if (!geldigEmail(v.email)) return { fout: 'Vul een geldig e-mailadres in.' };
  if (!v.bericht) return { fout: 'Schrijf een kort bericht: wat stuur je in?' };
  const ok = String(form.get('toestemming') ?? '').toLowerCase();
  if (!['ja', 'on', 'true', '1'].includes(ok)) return { fout: 'Geef toestemming voor gebruik op de site, anders kunnen we de inzending niet verwerken.' };
  return { velden: v };
}

// Controleert de bestanden (File-objecten met name, size, type). Geeft {fout} of {}.
export function controleerBestanden(bestanden) {
  if (bestanden.length > MAX_BESTANDEN) return { fout: `Maximaal ${MAX_BESTANDEN} bestanden per inzending.` };
  let totaal = 0;
  for (const b of bestanden) {
    const ext = extensie(b.name);
    if (!TOEGESTAAN[ext]) return { fout: `Bestandstype niet toegestaan: ${b.name}. Toegestaan: jpg, png, webp, tif, pdf, mp4, mov.` };
    if (b.size > MAX_PER_BESTAND) return { fout: `${b.name} is groter dan 25 MB.` };
    totaal += b.size;
  }
  if (totaal > MAX_TOTAAL) return { fout: 'De bestanden samen zijn groter dan 90 MB. Stuur ze in delen.' };
  return {};
}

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
    `Bestanden (${bestanden.length}): ${bestanden.length ? bestanden.map((b) => b.naam).join(', ') : 'geen'}`,
    `Inboxmap: inbox/${map}/ (bucket vvv-historie-orginelen)`,
    '',
    'Toestemming gegeven voor gebruik met naamsvermelding. De beeldbank verwerkt de map bij de volgende inboxronde.',
  ].filter((x) => x !== null).join('\n');
}
