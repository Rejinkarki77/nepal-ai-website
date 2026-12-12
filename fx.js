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
