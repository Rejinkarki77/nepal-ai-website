// Gatekeeper for contact-form inquiries. The browser posts here instead of straight to the
// database, so spam can be filtered before anything is stored. Same insert-only public key the
// counter uses; it lives server-side only, so it is no longer exposed in the page source.
// A dropped submission still returns ok:true, so bots get no signal and do not retry.

const SUPABASE_URL = 'https://svjglbxmeodcfiodupvf.supabase.co';
const SUPABASE_KEY = 'sb_publishable_HdtavQYEN0VP1gEAYQU7vg_xRw2Gvbv';
const ALLOWED_HOSTS = [/^nepal-ai-website\.pages\.dev$/, /^[a-z0-9-]+\.nepal-ai-website\.pages\.dev$/, /^(www\.)?nexaflownp\.com$/];
const BOT = /bot|crawl|spider|slurp|headless|lighthouse|pagespeed|preview|monitor|curl|wget|python|node-fetch|axios|go-http/i;

const hits = new Map();
function throttled(ip, limit = 5, windowMs = 600000) { // a real person sends an inquiry rarely
  const now = Date.now();
  const e = hits.get(ip);
  if (!e || now > e.reset) { hits.set(ip, { n: 1, reset: now + windowMs }); if (hits.size > 5000) hits.clear(); return false; }
  e.n += 1;
  return e.n > limit;
}

const clip = (v, n) => String(v == null ? '' : v).replace(/[\u0000-\u001f\u007f]/g, '').trim().slice(0, n);
const json = (obj, status = 200) => new Response(JSON.stringify(obj), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff' } });
const EMAIL = /^[^\s@]+@(?:[^\s@.]+\.)+[^\s@.]{2,}$/;
const isContact = (v) => EMAIL.test(v) || /^\d{10}$/.test(v); // a valid email, or exactly 10 digits — matches the website form

export async function onRequestPost({ request }) {
  const origin = request.headers.get('Origin');
  try { if (!origin || !ALLOWED_HOSTS.some((re) => re.test(new URL(origin).hostname))) return json({ error: 'forbidden' }, 403); } catch { return json({ error: 'forbidden' }, 403); }

  let d; try { d = await request.json(); } catch { return json({ error: 'bad_request' }, 400); }

  // Silent drops: a bot gets ok:true and no reason, so it never learns why or retries.
  const ua = request.headers.get('User-Agent') || '';
  if (!ua || BOT.test(ua)) return json({ ok: true });
  if (clip(d && d.hp, 10)) return json({ ok: true });            // honeypot field was filled
  if (Number(d && d.elapsed) < 2500) return json({ ok: true });  // submitted faster than a human can
  if (throttled(request.headers.get('CF-Connecting-IP') || 'unknown')) return json({ ok: true });

  // Real submission: validate the same way the form does, then compose the note server-side.
  const name = clip(d.name, 120);
  const reach = clip(d.reach, 120).replace(/[०-९]/g, (c) => c.charCodeAt(0) - 0x966); // Nepali digits
  if (!name || !isContact(reach)) return json({ error: 'invalid' }, 422);

  const noteText = clip(d.note, 1800);
  const message = [`Reply to: ${reach}`, clip(d.day, 40) && `Best day for a call: ${clip(d.day, 40)}`, noteText && '\n' + noteText].filter(Boolean).join('\n').slice(0, 2000);
  const row = { name, business: null, business_type: clip(d.service, 60), message, source: clip(d.source, 80) || 'website form' };

  try {
    const r = await fetch(SUPABASE_URL + '/rest/v1/leads', {
      method: 'POST', signal: AbortSignal.timeout(10000),
      headers: { 'Content-Type': 'application/json', apikey: SUPABASE_KEY, Authorization: 'Bearer ' + SUPABASE_KEY, Prefer: 'return=minimal' },
      body: JSON.stringify(row),
    });
    return r.ok ? json({ ok: true }) : json({ error: 'store_failed' }, 502);
  } catch { return json({ error: 'store_failed' }, 502); }
}

export const onRequest = () => json({ error: 'method_not_allowed' }, 405);
