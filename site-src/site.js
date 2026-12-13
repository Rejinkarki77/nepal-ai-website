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
$$("[data-mail]").forEach(mail);
$$("[data-email-text]").forEach((e) => { e.textContent = CONFIG.email; });

/* phone menu */
const menu = $("#mobile-menu-btn"), links = $("#nav-links");
if (menu) {
  const set = (o) => { links.classList.toggle("open", o); menu.setAttribute("aria-expanded", o); };
  menu.addEventListener("click", () => set(!links.classList.contains("open")));
  links.addEventListener("click", (e) => { if (e.target.closest("a")) set(false); });
  addEventListener("keydown", (e) => { if (e.key === "Escape" && links.classList.contains("open")) { set(false); menu.focus(); } });
}

/* the 3D piece loads after the page is ready, so it never delays the text */
const stage = $("[data-sculpture]");
if (stage) {
  const start = () => (window.requestIdleCallback || setTimeout)(() => import(stage.dataset.src).then((m) => m.default(stage, stage.dataset.sculpture)).catch(() => {}));
  document.readyState === "complete" ? start() : addEventListener("load", start);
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
  const T = TEXT, f = form.elements, state = $(".state", form), btn = $("button", form), label = btn.textContent;
  const wanted = new URLSearchParams(location.search).get("service");
  if (wanted) { const o = $$("option", f.service).find((x) => x.dataset.key === wanted); if (o) o.selected = true; }
  // the email and WhatsApp cards carry the chosen service
  const sync = () => {
    $$(".booking-channels [data-mail]").forEach((a) => { a.dataset.mail = f.service.value; mail(a); });
    $$(".booking-channels [data-whatsapp]").forEach((a) => { a.href = `https://wa.me/${a.dataset.number}?text=${encodeURIComponent(T.subject.replace("{service}", () => f.service.value))}`; });
  };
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

    const when = [f.day.value, f.time.value].filter(Boolean).join(", ");
    const note = [`Reply to: ${reach}`, when && `Preferred time: ${when}`, f.note.value.trim() && "\n" + f.note.value.trim()].filter(Boolean).join("\n").slice(0, 2000);
    btn.disabled = true; btn.textContent = T.sending;
    let ok = false;
    try {
      const r = await fetch(CONFIG.db + "/rest/v1/leads", {
        method: "POST", signal: AbortSignal.timeout(12000),
        headers: { "Content-Type": "application/json", apikey: CONFIG.key, Authorization: "Bearer " + CONFIG.key, Prefer: "return=minimal" },
        body: JSON.stringify({ name: name.slice(0, 120), business: null, business_type: f.service.value.slice(0, 60), message: note, source: (new URLSearchParams(location.search).get("utm_source") || "booking form").slice(0, 80) })
      });
      ok = r.ok;
    } catch (_) {}
    btn.disabled = false; btn.textContent = label;
    if (ok) { form.reset(); sync(); thanks(); return; }
    const a = document.createElement("a"); a.textContent = CONFIG.email;
    a.href = `mailto:${CONFIG.email}?subject=${encodeURIComponent("Booking: " + f.service.value)}&body=${encodeURIComponent(name + "\n" + note)}`;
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
