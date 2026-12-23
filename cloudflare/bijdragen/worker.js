// Cloudflare Worker: bijdragenformulier van de VVV-historiesite (besluit Dave 23-12-2026).
// POST multipart/form-data -> bestanden + map.txt + inzending.json in inbox/inzending-…/ van de privé-bucket,
// daarna een meldingsmail. Zie README.md voor de inrichting; geen geheimen in deze map.
import { EmailMessage } from 'cloudflare:email';
import {
  controleerVelden, controleerBestanden, veiligeNaam, mapNaam, maakMapTxt, maakInzending,
  toegestaan, maakMail, mailTekst, extensie, TOEGESTAAN,
} from './lib.js';

function antwoord(body, status, origin, env) {
  const h = { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', Vary: 'Origin' };
  if (toegestaan(origin, env.TOEGESTANE_ORIGINS)) {
    h['Access-Control-Allow-Origin'] = origin;
    h['Access-Control-Allow-Methods'] = 'POST, OPTIONS';
    h['Access-Control-Allow-Headers'] = 'Content-Type';
    h['Access-Control-Max-Age'] = '86400';
  }
  return new Response(body === null ? null : JSON.stringify(body), { status, headers: h });
}

async function turnstileOk(token, ip, env) {
  if (!token || !env.TURNSTILE_SECRET) return false;
  const f = new FormData();
  f.append('secret', env.TURNSTILE_SECRET);
  f.append('response', token);
  if (ip) f.append('remoteip', ip);
  try {
    const r = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', { method: 'POST', body: f });
    const j = await r.json();
    return j.success === true;
  } catch {
    return false;
  }
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get('Origin') || '';
    if (request.method === 'OPTIONS') return antwoord(null, toegestaan(origin, env.TOEGESTANE_ORIGINS) ? 204 : 403, origin, env);
    if (request.method !== 'POST') return antwoord({ ok: false, fout: 'Alleen POST is toegestaan.' }, 405, origin, env);
    if (!toegestaan(origin, env.TOEGESTANE_ORIGINS)) return antwoord({ ok: false, fout: 'Herkomst niet toegestaan.' }, 403, origin, env);

    const lengte = Number(request.headers.get('Content-Length') || 0);
    if (lengte > 95 * 1024 * 1024) return antwoord({ ok: false, fout: 'De inzending is te groot (max. 90 MB). Stuur ze in delen.' }, 413, origin, env);

    let form;
    try {
      form = await request.formData();
    } catch {
      return antwoord({ ok: false, fout: 'Het formulier kon niet worden gelezen.' }, 400, origin, env);
    }

    // honeypot: een veld dat mensen niet zien; gevuld = bot. Doe alsof het gelukt is.
    if (String(form.get('website') ?? '').trim()) return antwoord({ ok: true, id: 'ontvangen' }, 200, origin, env);

    const ip = request.headers.get('CF-Connecting-IP') || '';
    if (!(await turnstileOk(form.get('cf-turnstile-response'), ip, env)))
      return antwoord({ ok: false, fout: 'De controle tegen spam is mislukt. Laad de pagina opnieuw en probeer het nog eens.' }, 400, origin, env);

    const { velden, fout } = controleerVelden(form);
    if (fout) return antwoord({ ok: false, fout }, 400, origin, env);

    const bestanden = form.getAll('bestanden').filter((b) => typeof b === 'object' && b && b.size > 0);
    const fb = controleerBestanden(bestanden);
    if (fb.fout) return antwoord({ ok: false, fout: fb.fout }, 400, origin, env);

    const nu = new Date();
    const map = mapNaam(nu, crypto.randomUUID().replace(/-/g, '').slice(0, 6));
    const pad = `inbox/${map}/`;
    const bezet = new Set(), opgeslagen = [];
    try {
      for (const b of bestanden) {
        const naam = veiligeNaam(b.name, bezet);
        await env.ORIGINELEN.put(pad + naam, b.stream(), { httpMetadata: { contentType: TOEGESTAAN[extensie(naam)] } });
        opgeslagen.push({ naam, origineel: b.name, bytes: b.size, type: b.type || TOEGESTAAN[extensie(naam)] });
      }
      await env.ORIGINELEN.put(pad + 'map.txt', maakMapTxt(velden, map), { httpMetadata: { contentType: 'text/plain; charset=utf-8' } });
      await env.ORIGINELEN.put(pad + 'inzending.json',
        JSON.stringify(maakInzending(velden, map, opgeslagen, nu, { land: request.cf?.country || null }), null, 1),
        { httpMetadata: { contentType: 'application/json; charset=utf-8' } });
    } catch (e) {
      console.error('opslaan mislukt', map, e);
      return antwoord({ ok: false, fout: 'Opslaan is mislukt. Probeer het later opnieuw of mail naar Info@Good-Old.nl.' }, 500, origin, env);
    }

    // melding: mislukt die, dan blijft de inzending gewoon bewaard
    try {
      const raw = maakMail({
        van: env.MELDING_VAN, aan: env.MELDING_AAN, antwoord: velden.email,
        onderwerp: `Nieuwe inzending: ${velden.naam} (${opgeslagen.length} bestand${opgeslagen.length === 1 ? '' : 'en'})`,
        tekst: mailTekst(velden, map, opgeslagen), nu, msgId: map,
      });
      await env.MELDING.send(new EmailMessage(env.MELDING_VAN, env.MELDING_AAN, raw));
    } catch (e) {
      console.error('melding mislukt', map, e);
    }

    return antwoord({ ok: true, id: map }, 200, origin, env);
  },
};
