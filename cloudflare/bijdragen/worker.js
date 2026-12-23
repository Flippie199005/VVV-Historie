// Cloudflare Worker: bijdragenformulier van de VVV-historiesite (besluit Dave 23-12-2026).
// Bestanden gaan in stukken via de R2-multipart-API van de binding, zodat ook grote video's passen
// (één Worker-verzoek is max. 100 MB). Endpoints (zie README.md):
//   POST /start     velden + lijst bestanden -> inboxmap, multipart-uploads, upload-token
//   PUT  /deel      één stuk van een bestand (?id=&bestand=&uploadId=&nr=&token=) -> {etag}
//   POST /klaar     token + per bestand de stukken -> uploads afronden, inzending.json, meldingsmail
//   POST /afbreken  token -> uploads afbreken en de map weer leegmaken
// Geen geheimen in deze map: TURNSTILE_SECRET en UPLOAD_SLEUTEL zijn Worker-secrets.
import { EmailMessage } from 'cloudflare:email';
import {
  controleerVelden, controleerBestanden, controleerDelen, deelGrootte, mapNaam, maakMapTxt, maakInzending,
  toegestaan, maakMail, mailTekst, maakToken, tokenOk, geldigeId, DEELGROOTTE,
} from './lib.js';

const nuSec = () => Math.floor(Date.now() / 1000);

function antwoord(body, status, origin, env) {
  const h = { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', Vary: 'Origin' };
  if (toegestaan(origin, env.TOEGESTANE_ORIGINS)) {
    h['Access-Control-Allow-Origin'] = origin;
    h['Access-Control-Allow-Methods'] = 'POST, PUT, OPTIONS';
    h['Access-Control-Allow-Headers'] = 'Content-Type';
    h['Access-Control-Max-Age'] = '86400';
  }
  return new Response(body === null ? null : JSON.stringify(body), { status, headers: h });
}

async function turnstileOk(token, ip, env) {
  if (!token || !env.TURNSTILE_SECRET) return false;
  const f = new FormData();
  f.append('secret', env.TURNSTILE_SECRET);
  f.append('response', String(token));
  if (ip) f.append('remoteip', ip);
  try {
    const r = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', { method: 'POST', body: f });
    return (await r.json()).success === true;
  } catch {
    return false;
  }
}

const json = async (request) => { try { return await request.json(); } catch { return null; } };
const statusPad = (id) => `inbox/${id}/inzending.json`;
async function leesStatus(env, id) {
  const o = await env.ORIGINELEN.get(statusPad(id));
  return o ? JSON.parse(await o.text()) : null;
}
const schrijf = (env, key, tekst, type) => env.ORIGINELEN.put(key, tekst, { httpMetadata: { contentType: type } });

async function start(request, env, ip) {
  const b = await json(request);
  if (!b) return [400, { ok: false, fout: 'Het formulier kon niet worden gelezen.' }];
  if (String(b.website ?? '').trim()) return [200, { ok: true, id: 'ontvangen', uploads: [], deelgrootte: DEELGROOTTE, token: '' }];  // honeypot
  if (!(await turnstileOk(b['cf-turnstile-response'], ip, env)))
    return [400, { ok: false, fout: 'De controle tegen spam is mislukt. Laad de pagina opnieuw en probeer het nog eens.' }];
  const { velden, fout } = controleerVelden(b);
  if (fout) return [400, { ok: false, fout }];
  const cb = controleerBestanden(b.bestanden ?? []);
  if (cb.fout) return [400, { ok: false, fout: cb.fout }];

  const nu = new Date();
  const id = mapNaam(nu, crypto.randomUUID().replace(/-/g, '').slice(0, 6));
  const uploads = [];
  for (const f of cb.bestanden) {
    const key = `inbox/${id}/${f.naam}`;
    const mu = await env.ORIGINELEN.createMultipartUpload(key, { httpMetadata: { contentType: f.type } });
    f.uploadId = mu.uploadId;
    uploads.push({ bestand: f.naam, origineel: f.origineel, key, uploadId: mu.uploadId, delen: f.delen });
  }
  // map.txt meteen: een bestand dat al klaar is vóór /klaar heeft zo bij een inboxronde toch bron en rechten
  await schrijf(env, `inbox/${id}/map.txt`, maakMapTxt(velden, id), 'text/plain; charset=utf-8');
  await schrijf(env, statusPad(id), JSON.stringify(maakInzending(velden, id, cb.bestanden, nu,
    { status: 'bezig', land: request.cf?.country || null }), null, 1), 'application/json; charset=utf-8');
  return [200, { ok: true, id, uploads, deelgrootte: DEELGROOTTE, token: await maakToken(id, env.UPLOAD_SLEUTEL, nuSec()) }];
}

async function deel(request, env, url) {
  const q = url.searchParams, id = q.get('id') || '', naam = q.get('bestand') || '', nr = Number(q.get('nr'));
  if (!geldigeId(id) || !(await tokenOk(q.get('token'), id, env.UPLOAD_SLEUTEL, nuSec())))
    return [403, { ok: false, fout: 'Deze upload is verlopen of ongeldig. Begin opnieuw.' }];
  const st = await leesStatus(env, id);
  const f = st?.status === 'bezig' && st.bestanden.find((x) => x.naam === naam && x.uploadId === q.get('uploadId'));
  if (!f) return [404, { ok: false, fout: 'Onbekend bestand of upload.' }];
  const verwacht = deelGrootte(f.grootte, nr);
  if (verwacht < 0) return [400, { ok: false, fout: 'Ongeldig stuknummer.' }];
  // met Content-Length gaat het stuk als stroom door; zonder (zelden) eerst in het geheugen (max. 50 MB)
  const cl = request.headers.get('Content-Length');
  const body = cl === null ? await request.arrayBuffer() : request.body;
  const lengte = cl === null ? body.byteLength : Number(cl);
  if (lengte !== verwacht) return [400, { ok: false, fout: `Stuk ${nr} van ${f.origineel} heeft niet de verwachte grootte.` }];
  const mu = env.ORIGINELEN.resumeMultipartUpload(`inbox/${id}/${naam}`, f.uploadId);
  const p = await mu.uploadPart(nr, body);
  return [200, { ok: true, nr, etag: p.etag }];
}

async function klaar(request, env) {
  const b = await json(request);
  const id = b?.id || '';
  if (!geldigeId(id) || !(await tokenOk(b.token, id, env.UPLOAD_SLEUTEL, nuSec())))
    return [403, { ok: false, fout: 'Deze upload is verlopen of ongeldig. Begin opnieuw.' }];
  const st = await leesStatus(env, id);
  if (!st) return [404, { ok: false, fout: 'Onbekende inzending.' }];
  if (st.status === 'klaar') return [200, { ok: true, id }];   // tweede keer /klaar: al gelukt
  const cd = controleerDelen(st.bestanden, b.delen);
  if (cd.fout) return [400, { ok: false, fout: cd.fout }];
  for (const f of st.bestanden) {
    const mu = env.ORIGINELEN.resumeMultipartUpload(`inbox/${id}/${f.naam}`, f.uploadId);
    await mu.complete(cd.delen[f.naam]);
  }
  const nu = new Date();
  st.status = 'klaar';
  st.afgerond = nu.toISOString();
  await schrijf(env, statusPad(id), JSON.stringify(st, null, 1), 'application/json; charset=utf-8');

  try {   // melding: mislukt die, dan blijft de inzending gewoon bewaard
    const n = st.bestanden.length;
    const raw = maakMail({
      van: env.MELDING_VAN, aan: env.MELDING_AAN, antwoord: st.email,
      onderwerp: `Nieuwe inzending: ${st.naam} (${n} bestand${n === 1 ? '' : 'en'})`,
      tekst: mailTekst(st, id, st.bestanden), nu, msgId: id,
    });
    await env.MELDING.send(new EmailMessage(env.MELDING_VAN, env.MELDING_AAN, raw));
  } catch (e) {
    console.error('melding mislukt', id, e);
  }
  return [200, { ok: true, id }];
}

async function afbreken(request, env) {
  const b = await json(request);
  const id = b?.id || '';
  if (!geldigeId(id) || !(await tokenOk(b.token, id, env.UPLOAD_SLEUTEL, nuSec())))
    return [403, { ok: false, fout: 'Deze upload is verlopen of ongeldig.' }];
  const st = await leesStatus(env, id);
  if (st?.status === 'klaar') return [400, { ok: false, fout: 'Deze inzending is al afgerond.' }];
  for (const f of st?.bestanden || []) {
    try { await env.ORIGINELEN.resumeMultipartUpload(`inbox/${id}/${f.naam}`, f.uploadId).abort(); } catch { /* al weg */ }
  }
  const lijst = await env.ORIGINELEN.list({ prefix: `inbox/${id}/` });
  if (lijst.objects.length) await env.ORIGINELEN.delete(lijst.objects.map((o) => o.key));
  return [200, { ok: true, id }];
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get('Origin') || '';
    const url = new URL(request.url);
    if (request.method === 'OPTIONS') return antwoord(null, toegestaan(origin, env.TOEGESTANE_ORIGINS) ? 204 : 403, origin, env);
    if (!toegestaan(origin, env.TOEGESTANE_ORIGINS)) return antwoord({ ok: false, fout: 'Herkomst niet toegestaan.' }, 403, origin, env);
    const route = `${request.method} ${url.pathname.replace(/\/+$/, '')}`;
    try {
      let r;
      if (route === 'POST /start') r = await start(request, env, request.headers.get('CF-Connecting-IP') || '');
      else if (route === 'PUT /deel') r = await deel(request, env, url);
      else if (route === 'POST /klaar') r = await klaar(request, env);
      else if (route === 'POST /afbreken') r = await afbreken(request, env);
      else r = [404, { ok: false, fout: 'Onbekend adres. Gebruik /start, /deel, /klaar of /afbreken.' }];
      return antwoord(r[1], r[0], origin, env);
    } catch (e) {
      console.error('fout', route, e);
      return antwoord({ ok: false, fout: 'Er ging iets mis bij het opslaan. Probeer het opnieuw of mail naar Info@Good-Old.nl.' }, 500, origin, env);
    }
  },
};
