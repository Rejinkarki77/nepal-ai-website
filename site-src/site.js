"use strict";
/* Nexaflow. Readable source; build.py writes the minified /site.js. Edit the block below when details change. */
const CONFIG = {
  email: ["nexaflownp", "gmail.com"].join("@"), // joined at run time so simple scrapers do not pick it up
  // The publishable key can only ADD a booking, never read one. A database trigger then emails each booking to the inbox.
  db: "https://svjglbxmeodcfiodupvf.supabase.co",
  key: "sb_publishable_HdtavQYEN0VP1gEAYQU7vg_xRw2Gvbv"
};
const LOADED = Date.now();
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];

/* email: data-mail holds the service name; the link opens a ready-made message */
const TEXT = $("#booking-text") ? JSON.parse($("#booking-text").textContent) : null;
const mail = (a) => { const s = a.dataset.mail; a.href = "mailto:" + CONFIG.email + (s ? "?subject=" + encodeURIComponent(TEXT ? TEXT.subject.replace("{service}", () => s) : s + " | Nexaflow") : ""); };
$$("[data-mail]").forEach((a) => { a.textContent = CONFIG.email; mail(a); });

/* phone menu */
const menu = $(".burger"), links = $("#links");
if (menu) {
  const set = (o) => { links.classList.toggle("open", o); menu.setAttribute("aria-expanded", o); };
  menu.addEventListener("click", () => set(!links.classList.contains("open")));
  links.addEventListener("click", (e) => { if (e.target.closest("a")) set(false); });
  addEventListener("keydown", (e) => { if (e.key === "Escape" && links.classList.contains("open")) { set(false); menu.focus(); } });
}

/* the field study in the hero: 46 contour lines between a small shape and a large one, both traced from the Figma design.
   They drift slowly and lean a little towards the mouse. Stops off screen; stays still for people who ask for less motion. */
const art = $("[data-field]");
if (art) {
  const W = 548, H = 490, CX = 282, CY = 243, RINGS = 46, STEPS = 168, TAU = Math.PI * 2;
  const INNER = [[-109, 42], [-79, 26], [-25, 50], [-5, 57], [12, 51], [48, 36], [83, 43], [110, 46], [139, 46], [168, 39], [193, 57], [206, 67], [231, 55]];
  const OUTER = [[-98, 109], [-70, 168], [-39.5, 259], [-15, 340], [12.5, 272], [29, 259], [43.5, 267], [75, 236], [101.5, 202], [135.5, 175], [167, 289], [181, 338], [203, 306], [215, 232], [230, 163]];
  const round = (pts) => Array.from({ length: STEPS }, (_, k) => { // smooth closed curve through the traced points
    const n = pts.length, first = pts[0][0]; let a = (k / STEPS) * 360 - 180; while (a < first) a += 360; while (a >= first + 360) a -= 360;
    let i = n - 1; while (pts[i][0] > a) i--;
    const at = (j) => { const q = pts[((j % n) + n) % n]; return [q[0] + 360 * Math.floor(j / n), q[1]]; };
    const [p0, p1, p2, p3] = [at(i - 1), at(i), at(i + 1), at(i + 2)], d = p2[0] - p1[0], t = (a - p1[0]) / d;
    const m1 = ((p2[1] - p0[1]) / (p2[0] - p0[0])) * d, m2 = ((p3[1] - p1[1]) / (p3[0] - p1[0])) * d, t2 = t * t, t3 = t2 * t;
    return (2 * t3 - 3 * t2 + 1) * p1[1] + (t3 - 2 * t2 + t) * m1 + (3 * t2 - 2 * t3) * p2[1] + (t3 - t2) * m2;
  });
  const inner = round(INNER), outer = round(OUTER), ang = inner.map((_, k) => (k / STEPS) * TAU - Math.PI), cos = ang.map(Math.cos), sin = ang.map(Math.sin);
  const canvas = document.createElement("canvas"), g = canvas.getContext("2d"), lean = { x: 0, y: 0, tx: 0, ty: 0 };
  art.prepend(canvas);
  let scale = 1, line, glow, time = 0, last = 0, id = 0, seen = false;
  const draw = () => {
    g.setTransform(scale, 0, 0, scale, 0, 0); g.clearRect(0, 0, W, H);
    g.fillStyle = glow; g.fillRect(0, 0, W, H); g.strokeStyle = line; g.lineWidth = 1.1;
    for (let i = 0; i < RINGS; i++) {
      const t = i / (RINGS - 1), x0 = CX + lean.x * (1 - t), y0 = CY + lean.y * (1 - t), sway = 0.006 + 0.016 * t;
      g.globalAlpha = (i % 2 ? 0.5 : 0.86) * (1 - 0.25 * t); g.beginPath();
      for (let k = 0; k <= STEPS; k++) {
        const j = k % STEPS, a = ang[j], r = (inner[j] + (outer[j] - inner[j]) * t) * (1 + sway * Math.sin(2 * a - time * 0.55 + t * 3.2) + sway * 0.8 * Math.sin(3 * a + time * 0.4 - t * 2.4));
        k ? g.lineTo(x0 + r * cos[j], y0 + r * sin[j]) : g.moveTo(x0 + r * cos[j], y0 + r * sin[j]);
      }
      g.stroke();
    }
    g.globalAlpha = 1;
  };
  const size = () => {
    const w = art.clientWidth || W; scale = (w / W) * Math.min(devicePixelRatio || 1, 2); canvas.width = Math.round(W * scale); canvas.height = Math.round(H * scale);
    line = g.createRadialGradient(190, 112, 0, 190, 112, 430); [[0, "#FFB993"], [0.3, "#E08E69"], [0.55, "#A8654B"], [0.78, "#B8795B"], [1, "#8A5642"]].forEach(([p, c]) => line.addColorStop(p, c));
    glow = g.createRadialGradient(306, 236, 0, 306, 236, 215); [[0, "rgba(128,58,36,.6)"], [0.45, "rgba(110,52,34,.3)"], [1, "rgba(120,55,34,0)"]].forEach(([p, c]) => glow.addColorStop(p, c));
    draw();
  };
  const tick = (now) => { const step = Math.min((now - last) / 1000, 0.05); last = now; time += step; const e = 1 - Math.pow(0.95, step * 60); lean.x += (lean.tx - lean.x) * e; lean.y += (lean.ty - lean.y) * e; draw(); id = requestAnimationFrame(tick); };
  const run = () => { cancelAnimationFrame(id); if (seen && !document.hidden && !matchMedia("(prefers-reduced-motion: reduce)").matches) { last = performance.now(); id = requestAnimationFrame(tick); } };
  size(); new ResizeObserver(size).observe(art);
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; run(); }).observe(art);
  document.addEventListener("visibilitychange", run);
  addEventListener("pointermove", (e) => { const r = art.getBoundingClientRect(), c = (v) => Math.max(-1, Math.min(1, v)); lean.tx = 22 * c((e.clientX - r.left - r.width / 2) / r.width); lean.ty = 16 * c((e.clientY - r.top - r.height / 2) / r.height); }, { passive: true });
}

/* circuit line through the AI steps, drawn from the real position of each number */
const flow = $(".flow");
if (flow) {
  const mk = (n, c, a = {}) => { const e = document.createElementNS("http://www.w3.org/2000/svg", n); e.setAttribute("class", c); for (const k in a) e.setAttribute(k, a[k]); return e; };
  const svg = mk("svg", "flow__circuit", { "aria-hidden": "true", focusable: "false" }), trace = mk("path", "flow__trace"), pulse = mk("path", "flow__pulse", { pathLength: "1" }), stubs = mk("g", "");
  svg.append(trace, stubs, pulse); flow.append(svg);
  const draw = () => {
    const f = flow.getBoundingClientRect(), p = $$("li > b", flow).map((b) => { const r = b.getBoundingClientRect(); return { x: r.left - f.left + r.width / 2, y: r.top - f.top + r.height / 2 }; });
    let d = `M${p[0].x} ${p[0].y}`; stubs.replaceChildren();
    for (let i = 0; i < p.length - 1; i++) {
      const x = p[0].x, a = p[i].y, n = p[i + 1].y - a, y1 = a + n * .36, y2 = a + n * .64;
      d += ` V${y1} H${x + 10} V${y2} H${x} V${p[i + 1].y}`;
      stubs.append(mk("path", "flow__stub", { d: `M${x + 10} ${a + n / 2} H${x + 32}` }), mk("circle", "flow__dot", { cx: x + 34, cy: a + n / 2, r: 3 }));
    }
    trace.setAttribute("d", d); pulse.setAttribute("d", d);
  };
  new ResizeObserver(draw).observe(flow);
  new IntersectionObserver(([e]) => flow.classList.toggle("is-off", !e.isIntersecting)).observe(flow);
}

/* booking form */
const form = $("#booking");
if (form) {
  const T = TEXT, f = form.elements, state = $(".state", form), btn = $("button", form), word = $("span", btn), label = word.textContent;
  const wanted = new URLSearchParams(location.search).get("service");
  if (wanted) { const o = $$("option", f.service).find((x) => x.dataset.key === wanted); if (o) o.selected = true; }
  const sync = () => $$("[data-mail]").forEach((a) => { a.dataset.mail = f.service.value; mail(a); }); // the email link carries the chosen service
  f.service.addEventListener("change", sync); sync();
  const now = new Date(); f.day.min = new Date(now - now.getTimezoneOffset() * 6e4).toISOString().slice(0, 10);

  const isContact = (v) => /^\S+@\S+\.\S{2,}$/.test(v) || (/^[\d\s()+-]+$/.test(v) && v.replace(/\D/g, "").length >= 7 && v.replace(/\D/g, "").length <= 15);
  const mark = (el, msg) => { $("#" + el.id + "-err").textContent = msg; msg ? el.setAttribute("aria-invalid", "true") : el.removeAttribute("aria-invalid"); };
  [f.person, f.reach].forEach((el) => el.addEventListener("input", () => mark(el, "")));

  form.addEventListener("submit", async (e) => {
    e.preventDefault(); state.textContent = ""; delete state.dataset.kind;
    const name = f.person.value.trim(), reach = f.reach.value.trim().replace(/[०-९]/g, (c) => c.charCodeAt(0) - 0x966); // Nepali digits
    mark(f.person, name ? "" : T.needName); mark(f.reach, isContact(reach) ? "" : T.needReach);
    const bad = $('[aria-invalid="true"]', form); if (bad) { bad.focus(); return; }
    const thanks = () => { state.dataset.kind = "ok"; state.textContent = T.ok.replace("{name}", () => name); };
    if (f.website.value || Date.now() - LOADED < 2500) { thanks(); return; } // bots fill the hidden field or submit at once

    const note = [`Reply to: ${reach}`, f.day.value && `Best day for a call: ${f.day.value}`, f.note.value.trim() && "\n" + f.note.value.trim()].filter(Boolean).join("\n").slice(0, 2000);
    btn.disabled = true; word.textContent = T.sending;
    let ok = false;
    try {
      const r = await fetch(CONFIG.db + "/rest/v1/leads", {
        method: "POST", signal: AbortSignal.timeout(12000),
        headers: { "Content-Type": "application/json", apikey: CONFIG.key, Authorization: "Bearer " + CONFIG.key, Prefer: "return=minimal" },
        body: JSON.stringify({ name: name.slice(0, 120), business: null, business_type: f.service.value.slice(0, 60), message: note, source: (new URLSearchParams(location.search).get("utm_source") || "website form").slice(0, 80) })
      });
      ok = r.ok;
    } catch (_) {}
    btn.disabled = false; word.textContent = label;
    if (ok) { form.reset(); sync(); thanks(); return; }
    const a = document.createElement("a"); a.textContent = CONFIG.email;
    a.href = `mailto:${CONFIG.email}?subject=${encodeURIComponent("Inquiry: " + f.service.value)}&body=${encodeURIComponent(name + "\n" + note)}`;
    state.dataset.kind = "bad"; state.append(T.bad + " ", a);
  });
}

/* visit count: no cookies, no IP address stored */
try {
  const k = "pv:" + location.pathname;
  if (navigator.doNotTrack !== "1" && !navigator.globalPrivacyControl && !sessionStorage.getItem(k)) {
    sessionStorage.setItem(k, "1");
    let ref = ""; if (document.referrer) { const h = new URL(document.referrer).hostname; if (h !== location.hostname) ref = h; }
    fetch("/api/hit", { method: "POST", keepalive: true, headers: { "Content-Type": "application/json" }, body: JSON.stringify({ path: location.pathname, ref, source: (new URLSearchParams(location.search).get("utm_source") || "").slice(0, 80) }) }).catch(() => {});
  }
} catch (_) {}
