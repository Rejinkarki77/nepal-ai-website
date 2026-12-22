"use strict";
/* Nexaflow. Readable source; build.py writes the minified /site.js. Edit the block below when details change. */
const CONFIG = {
  email: ["nexaflownp", "gmail.com"].join("@") // joined at run time so simple scrapers do not pick it up
  // The form posts to /api/lead (a Cloudflare function). The database key lives there, server-side only.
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

/* the wave behind the hero: contour lines between a small shape and a large one, both traced from the Figma design.
   New lines are born at the centre and travel outward without end, while the whole shape sways and leans towards the mouse.
   Stops off screen; stays still for people who ask for less motion. */
const field = $("[data-field]");
if (field) {
  const PER = 40, REACH = 2.6, STEPS = 144, TAU = Math.PI * 2, SPEED = 1.5; // lines per shape, how far they travel, points per line, lines born per second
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
  field.prepend(canvas);
  let w = 0, h = 0, dpr = 1, size = 1, cx = 0, cy = 0, line, glow, time = 0, last = 0, id = 0, seen = false;
  const draw = () => {
    g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, w, h); g.fillStyle = glow; g.fillRect(0, 0, w, h);
    g.setTransform(dpr * size, 0, 0, dpr * size, dpr * cx, dpr * cy); g.strokeStyle = line; g.lineWidth = 1.15 / size;
    const flow = time * SPEED, born = Math.floor(flow), part = flow - born;
    for (let i = 0; i < PER * REACH; i++) {
      const t = (i + part) / PER, near = Math.min(1, (i + part) / 2.5), far = t < 0.9 ? 1 : Math.max(0, 1 - (t - 0.9) / (REACH - 0.95)); // fade in at birth, fade out on the way
      g.globalAlpha = ((i - born) & 1 ? 0.46 : 0.82) * near * (0.12 + 0.88 * far * far); g.beginPath();
      const x0 = lean.x * Math.max(0, 1 - t * 0.5), y0 = lean.y * Math.max(0, 1 - t * 0.5), sway = 0.02 + 0.035 * Math.min(t, 1.2);
      for (let k = 0; k <= STEPS; k++) {
        const j = k % STEPS, a = ang[j], r = (inner[j] + (outer[j] - inner[j]) * t) * (1 + sway * Math.sin(2 * a - time * 0.8 + t * 3.2) + sway * 0.8 * Math.sin(3 * a + time * 0.6 - t * 2.4));
        k ? g.lineTo(x0 + r * cos[j], y0 + r * sin[j]) : g.moveTo(x0 + r * cos[j], y0 + r * sin[j]);
      }
      g.stroke();
    }
    g.globalAlpha = 1;
  };
  const fit = () => {
    w = field.clientWidth; h = field.clientHeight; if (!w || !h) return;
    dpr = Math.min(devicePixelRatio || 1, 1.5); canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
    const wide = w > 940; size = wide ? Math.max(1.15, Math.min(1.7, w / 1060)) : Math.max(0.72, w / 620); cx = w * (wide ? 0.715 : 0.56); cy = wide ? h * 0.5 : h - 190 * size;
    line = g.createRadialGradient(-92, -131, 0, -92, -131, 430); [[0, "#FFB993"], [0.3, "#E08E69"], [0.55, "#A8654B"], [0.78, "#B8795B"], [1, "#8A5642"]].forEach(([p, c]) => line.addColorStop(p, c));
    glow = g.createRadialGradient(cx + 24, cy - 7, 0, cx + 24, cy - 7, 300 * size); [[0, "rgba(128,58,36,.6)"], [0.45, "rgba(110,52,34,.28)"], [1, "rgba(120,55,34,0)"]].forEach(([p, c]) => glow.addColorStop(p, c));
    draw();
  };
  const tick = (now) => { const step = Math.min((now - last) / 1000, 0.05); last = now; time += step; const e = 1 - Math.pow(0.95, step * 60); lean.x += (lean.tx - lean.x) * e; lean.y += (lean.ty - lean.y) * e; draw(); id = requestAnimationFrame(tick); };
  const run = () => { cancelAnimationFrame(id); if (seen && !document.hidden && !matchMedia("(prefers-reduced-motion: reduce)").matches && !$(".hero.is-held, .intro.on:not(.land)")) { last = performance.now(); id = requestAnimationFrame(tick); } };
  fit(); new ResizeObserver(fit).observe(field);
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; run(); }).observe(field);
  document.addEventListener("visibilitychange", run); addEventListener("hold", run);
  addEventListener("pointermove", (e) => { const r = field.getBoundingClientRect(), c = (v) => Math.max(-1, Math.min(1, v)); lean.tx = 30 * c(((e.clientX - r.left) / r.width - 0.7) * 2); lean.ty = 20 * c(((e.clientY - r.top) / r.height - 0.5) * 2); }, { passive: true });
}

/* the laptop and phone in the hero: CSS plays the story, this only fits it to the space, starts it when the pictures are ready and pauses it */
const show = $("[data-show]");
if (show) {
  const hero = show.closest(".hero"), hold = $("[data-hold]"), still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  new ResizeObserver(() => show.style.setProperty("--s", show.clientWidth / 920)).observe(show);
  new IntersectionObserver(([e]) => hero.classList.toggle("is-off", !e.isIntersecting)).observe(show);
  hold.addEventListener("click", () => { const on = hero.classList.toggle("is-held"); hold.setAttribute("aria-label", on ? hold.dataset.play : hold.dataset.pause); dispatchEvent(new Event("hold")); });
  const pictures = Promise.all($$("img", show).map((i) => i.decode())).then(() => true, () => false); // a picture that fails to load leaves the wave on its own
  const start = async (landing) => { if (!(await pictures)) return false; show.classList.toggle("set", landing); show.classList.add("go"); hold.hidden = still; return true; };

  /* the 2 s logo film fills the screen, then shrinks onto the laptop. Skipped when someone comes back from another page of this
     site, opens the page part-way down, or asks for less motion, or when the page itself was slow to arrive. Any click, key, scroll or touch ends it early.
     Big sharp screens get the 4K film, the rest 1080p; AV1 where the browser plays it, as it is half the size. */
  const intro = $("[data-intro]"), box = $(".intro__box", intro), dark = $(".intro__dark", intro), film = $("video", intro), screen = $(".lap__screen", show), lap = $(".lap", show);
  const inside = document.referrer.startsWith(location.origin + "/") && performance.getEntriesByType("navigation")[0]?.type !== "reload";
  const full = () => { const w = intro.clientWidth, h = intro.clientHeight, s = Math.min(Math.max(w / 1600, h / 868), w / 1240), x = (w - 1600 * s) / 2, y = (h - 1000 * s) / 2; return [[x, y], [x + 1600 * s, y], [x + 1600 * s, y + 1000 * s], [x, y + 1000 * s]]; };
  const laptop = () => { const r = lap.getBoundingClientRect(), k = r.width / 900, m = new DOMMatrix(getComputedStyle(screen).transform); return [[0, 0], [640, 0], [640, 400], [0, 400]].map(([x, y]) => { const p = m.transformPoint({ x, y }); return [r.left + (p.x / p.w) * k, r.top + (p.y / p.w) * k]; }); };
  const place = ([[x0, y0], [x1, y1], [x2, y2], [x3, y3]]) => { // the flat box drawn onto any four corners
    const a = x1 - x2, b = x3 - x2, c = y1 - y2, d = y3 - y2, sx = x0 - x1 + x2 - x3, sy = y0 - y1 + y2 - y3, det = a * d - b * c, g = (sx * d - b * sy) / det, h = (a * sy - sx * c) / det, W = 1600, H = 1000;
    box.style.transform = `matrix3d(${[(x1 - x0 + g * x1) / W, (y1 - y0 + g * y1) / W, 0, g / W, (x3 - x0 + h * x3) / H, (y3 - y0 + h * y3) / H, 0, h / H, 0, 0, 1, 0, x0, y0, 0, 1].join()})`;
  };
  const events = ["pointerdown", "wheel", "keydown", "touchmove"], shut = () => { events.forEach((e) => removeEventListener(e, land)); intro.remove(); };
  let landed = false;
  async function land() {
    if (landed) return; landed = true; intro.classList.add("land"); dispatchEvent(new Event("hold")); // the wave waited under the film
    if (!film.videoWidth || !(await start(true))) { shut(); start(false); return; }
    const from = full(), zoom = (from[1][0] - from[0][0]) / Math.max(1, laptop()[1][0] - laptop()[0][0]), t0 = performance.now();
    const step = (now) => {
      const t = Math.min(1, Math.max(0, (now - t0) / 700)), p = t < 0.5 ? 4 * t ** 3 : 1 - (2 - 2 * t) ** 3 / 2, u = zoom > 1.01 ? (zoom ** (1 - p) - 1) / (zoom - 1) : 1 - p, to = laptop();
      place(from.map(([x, y], i) => [to[i][0] + (x - to[i][0]) * u, to[i][1] + (y - to[i][1]) * u]));
      dark.style.opacity = Math.min(1, Math.max(0, 1 - (t - 0.35) / 0.45)); // the page appears around the film, not before it has moved
      if (t < 1) return requestAnimationFrame(step);
      box.style.transition = "opacity .2s"; box.style.opacity = 0; setTimeout(shut, 250); // the same picture is waiting on the laptop
    };
    requestAnimationFrame(step);
  }
  if (still || inside || location.hash || scrollY > 40 || performance.now() > 2500) { intro.remove(); start(false); }
  else {
    intro.classList.add("on"); events.forEach((e) => addEventListener(e, land, { passive: true }));
    const k = innerWidth > 940 && innerWidth * devicePixelRatio > 2200 ? 2160 : 1080, av1 = film.canPlayType(`video/mp4; codecs="av01.0.${k > 1080 ? 12 : "08"}M.08"`) === "probably";
    film.src = `/media/hero/intro-${k}${av1 ? "-av1" : ""}.mp4`; film.preload = "auto";
    const late = setTimeout(land, 2200 - performance.now()); // slow connection: never more than about 2 s of dark
    film.addEventListener("playing", () => {
      if (landed) return; clearTimeout(late); setTimeout(land, 2500); place(full()); box.style.opacity = 1;
      const watch = () => { if (landed) return; place(full()); film.currentTime >= 1.3 ? land() : requestAnimationFrame(watch); }; watch();
    }, { once: true });
    film.addEventListener("error", land, { once: true }); film.play().catch(land);
  }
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

  /* one box, two answers: a valid email, or exactly 10 digits. functions/api/lead.js checks the same rule again. */
  const EMAIL = /^[^\s@]+@(?:[^\s@.]+\.)+[^\s@.]{2,}$/, tidy = (v) => v.replace(/[०-९]/g, (c) => c.charCodeAt(0) - 0x966).trim(); // Nepali digits become 0-9
  const isContact = (v) => EMAIL.test(v) || /^\d{10}$/.test(v);
  const mark = (el, msg) => { $("#" + el.id + "-err").textContent = msg; msg ? el.setAttribute("aria-invalid", "true") : el.removeAttribute("aria-invalid"); };
  f.person.addEventListener("input", () => mark(f.person, ""));
  const box = f.reach, judge = () => { const v = tidy(box.value), good = isContact(v); box.toggleAttribute("data-ok", good); if (good || !v) mark(box, ""); return good || !v; };
  let phone = "", extra = ""; // the digits showing, and any refused after the tenth
  box.addEventListener("input", (e) => {
    const raw = box.value.replace(/[०-९]/g, tidy), at = box.selectionStart;
    if (/\d/.test(raw) && /^[\d\s]+$/.test(raw)) { // only digits so far: a phone number
      const d = raw.replace(/\s/g, ""), eleventh = d.length === 11 && phone.length === 10 && e.inputType !== "insertFromPaste";
      extra = eleventh ? (at === raw.length ? extra + d[10] : "") : d.slice(10);
      phone = eleventh ? phone : d.slice(0, 10);
      if (phone !== box.value) { box.value = phone; const c = Math.min(10, raw.slice(0, at).replace(/\s/g, "").length - eleventh); box.setSelectionRange(c, c); }
    } else {
      if (extra && raw === phone + "@") box.value = phone + extra + "@"; // it was an email that starts with a long number
      phone = extra = "";
    }
    judge();
  });
  box.addEventListener("blur", () => { if (box.value !== tidy(box.value)) box.value = tidy(box.value); if (!judge()) mark(box, T.needReach); });

  form.addEventListener("submit", async (e) => {
    e.preventDefault(); state.textContent = ""; delete state.dataset.kind;
    const name = f.person.value.trim(), reach = tidy(box.value);
    mark(f.person, name ? "" : T.needName); mark(f.reach, isContact(reach) ? "" : T.needReach);
    const bad = $('[aria-invalid="true"]', form); if (bad) { bad.focus(); return; }
    const thanks = () => { state.dataset.kind = "ok"; state.textContent = T.ok.replace("{name}", () => name); };
    if (f.website.value || Date.now() - LOADED < 2500) { thanks(); return; } // bots fill the hidden field or submit at once

    const note = [`Reply to: ${reach}`, f.day.value && `Best day for a call: ${f.day.value}`, f.note.value.trim() && "\n" + f.note.value.trim()].filter(Boolean).join("\n").slice(0, 2000);
    btn.disabled = true; word.textContent = T.sending;
    let ok = false;
    try {
      const r = await fetch("/api/lead", {
        method: "POST", signal: AbortSignal.timeout(12000),
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, reach, service: f.service.value, day: f.day.value, note: f.note.value, hp: f.website.value, elapsed: Date.now() - LOADED, source: new URLSearchParams(location.search).get("utm_source") || "website form" })
      });
      ok = r.ok;
    } catch (_) {}
    btn.disabled = false; word.textContent = label;
    if (ok) { form.reset(); sync(); judge(); thanks(); return; }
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
