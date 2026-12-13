"use strict";
/* One entrance: the hero WhatsApp chat appears once the page has loaded, then plays its messages (app.js).
   Everything else on the page stays still. */
(function () {
  const hero = document.querySelector(".hero");
  if (!hero || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  function live() {
    if (hero.classList.contains("is-live")) return;
    hero.classList.add("is-live");
    window.dispatchEvent(new Event("nf:live"));
  }
  if (document.readyState === "complete") setTimeout(live, 300); else addEventListener("load", () => setTimeout(live, 300), { once: true });
  setTimeout(live, 2500); // never leave the chat hidden
})();

/* Hero showcase: Wave Fitness, NEXAFLOW, Atomy, one every 1.5 s. */
(function () {
  const slides = document.querySelectorAll(".tablet .slide");
  if (slides.length < 2 || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  let i = 0;
  setInterval(() => {
    slides[i].classList.remove("is-on");
    i = (i + 1) % slides.length;
    slides[i].classList.add("is-on");
  }, 1500);
})();

/* Hero 3D loop: keep it still (poster frame) for people who ask for reduced motion. */
(function () {
  const v = document.querySelector(".hero3d");
  if (v && matchMedia("(prefers-reduced-motion: reduce)").matches) { v.removeAttribute("autoplay"); v.pause(); }
})();

/* Pop-up for "WhatsApp AI that answers": opens on the same page, closes on Esc, the close button, outside click or the demo button. */
(function () {
  document.querySelectorAll("[data-pop]").forEach((b) => {
    const d = document.getElementById(b.dataset.pop);
    if (!d || typeof d.showModal !== "function") return;
    b.addEventListener("click", () => d.showModal());
    d.addEventListener("click", (e) => { if (e.target === d || e.target.closest("[data-close]")) d.close(); });
  });
})();

/* Scroll reveals: cards and rows rise in once as they enter the screen. Added by script, so with no script everything just shows. */
(function () {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches || !("IntersectionObserver" in window)) return;
  const groups = [".rules--cards", ".rules--tiles", ".plans", ".faq", ".work__list", ".why__list", ".steps", ".trades"];
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); } }), { threshold: 0.12, rootMargin: "0px 0px -6% 0px" });
  groups.forEach((g) => document.querySelectorAll(g).forEach((box) => [...box.children].forEach((el, i) => { el.style.setProperty("--rd", i); el.classList.add("reveal"); io.observe(el); })));
  document.querySelectorAll(".duo__a, .duo__b, .pop__x").forEach(() => {});
  document.querySelectorAll(".duo__a, .duo__b").forEach((el, i) => { el.style.setProperty("--rd", i); el.classList.add("reveal"); io.observe(el); });
})();


/* Pause the endless animations (ticker, flow dot, drifting project pictures) while they are off screen, so they never use the main thread during the hero scroll. */
(function () {
  if (!("IntersectionObserver" in window)) return;
  const io = new IntersectionObserver((es) => es.forEach((e) => e.target.classList.toggle("is-off", !e.isIntersecting)), { rootMargin: "100px" });
  document.querySelectorAll(".ticker, .flow, .work__list").forEach((el) => { el.classList.add("is-off"); io.observe(el); });
})();

/* Circuit flow: the line through the five steps of "WhatsApp AI that answers" is drawn as a circuit trace (right-angle jogs, side stubs ending in dots) with a signal that runs down it. Built from the real positions of the step circles, redrawn on resize. */
(function () {
  const flow = document.querySelector(".flow");
  if (!flow) return;
  const NS = "http://www.w3.org/2000/svg";
  const mk = (n, c, a) => { const e = document.createElementNS(NS, n); e.setAttribute("class", c); for (const k in a || {}) e.setAttribute(k, a[k]); return e; };
  const svg = mk("svg", "flow__circuit", { "aria-hidden": "true", focusable: "false" });
  const trace = mk("path", "flow__trace"), pulse = mk("path", "flow__pulse", { pathLength: "1" }), stubs = mk("g", "flow__stubs");
  svg.append(trace, stubs, pulse); flow.prepend(svg);
  function draw() {
    const nodes = [...flow.querySelectorAll("li > b")]; if (nodes.length < 2) return;
    const fr = flow.getBoundingClientRect();
    const p = nodes.map((b) => { const r = b.getBoundingClientRect(); return { x: r.left - fr.left + r.width / 2, y: r.top - fr.top + r.height / 2, h: r.height }; });
    const x = p[0].x, J = 10, S = 22; let d = `M${x} ${p[0].y}`; stubs.replaceChildren();
    for (let i = 0; i < p.length - 1; i++) {
      const a = p[i].y, b = p[i + 1].y, len = b - a, y1 = a + len * 0.28, y2 = a + len * 0.62;
      d += ` V${y1} H${x + J} V${y2} H${x} V${b}`;
      stubs.append(mk("path", "flow__stub", { d: `M${x + J} ${y1} H${x + J + S}` }), mk("circle", "flow__dot", { cx: x + J + S, cy: y1, r: 3 }));
    }
    trace.setAttribute("d", d); pulse.setAttribute("d", d);
  }
  draw();
  if ("ResizeObserver" in window) new ResizeObserver(draw).observe(flow); else addEventListener("resize", draw);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(draw);
})();
