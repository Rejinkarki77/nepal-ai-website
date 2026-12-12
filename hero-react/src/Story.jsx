import { useEffect, useRef, useState } from "react";

const N = 90;                       // frames rendered in Blender, scrubbed by scroll
const SRC = (i) => `/media/story/s_${String(i).padStart(3, "0")}.webp?v=1`;
const STEPS = [
  { at: 0, k: "01 / Your website", t: ["A website that", "looks like you."], d: "Built in Kathmandu, fast on a phone, in Nepali and English. Wave Fitness and Atomy Essence Nepal are live today." },
  { at: 0.33, k: "02 / WhatsApp", t: ["Replies in", "seconds."], d: "Customers ask about prices, menus and delivery. The assistant answers from what you approve, day and night." },
  { at: 0.62, k: "03 / Orders", t: ["Takes the order", "for you."], d: "The chat becomes an order or a booking, then reaches you as one clear list to confirm." },
  { at: 0.8, k: "04 / Control", t: ["You stay", "in charge."], d: "It only answers from what you approve. Anything unsure comes to you, and a person can take over any chat." },
  { at: 0.92, k: "05 / Start", t: ["Try it on your", "own menu."], d: "Your first demo is free, built on your own menu and prices.", cta: true },
];
const reduced = () => window.matchMedia("(prefers-reduced-motion: reduce)").matches;

export default function Story() {
  const sec = useRef(null), cv = useRef(null);
  const imgs = useRef([]);
  const [step, setStep] = useState(0);
  const calm = useRef(reduced());

  useEffect(() => {
    const section = sec.current, canvas = cv.current, ctx = canvas.getContext("2d");
    let want = calm.current ? N - 1 : 0, started = false, raf = 0, lastDrawn = -1;

    const load = (i) => { // i is 0-based
      if (imgs.current[i]) return;
      const im = new Image(); im.decoding = "async"; im.src = SRC(i + 1);
      im.onload = () => { if (Math.abs(i - want) < 3) draw(true); };
      imgs.current[i] = im;
    };
    const start = () => { // every 6th frame first so scrubbing works at once, then the rest
      if (started) return; started = true;
      const order = []; for (let s = 0; s < 6; s++) for (let i = s; i < N; i += 6) order.push(i);
      let k = 0; const pump = () => { for (let j = 0; j < 6 && k < order.length; j++) load(order[k++]); if (k < order.length) setTimeout(pump, 60); };
      pump();
    };
    const nearest = (i) => { for (let d = 0; d < N; d++) { for (const j of [i - d, i + d]) { const im = imgs.current[j]; if (im && im.complete && im.naturalWidth) return im; } } return null; };
    const fit = () => {
      const r = canvas.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, 1.75);
      const w = Math.round(r.width * dpr), h = Math.round(r.height * dpr);
      if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; lastDrawn = -1; }
    };
    function draw(force) {
      fit();
      if (!force && lastDrawn === want) return;
      const im = nearest(want); if (!im) return;
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      const portrait = canvas.width < canvas.height * 1.15; // phones: zoom in a little, the action is in the middle
      const s = Math.min(canvas.width / im.naturalWidth * (portrait ? 1.38 : 1), canvas.height / im.naturalHeight);
      const w = im.naturalWidth * s, h = im.naturalHeight * s;
      ctx.drawImage(im, (canvas.width - w) / 2, (canvas.height - h) / 2, w, h);
      lastDrawn = want;
    }
    const update = () => {
      raf = 0;
      const r = section.getBoundingClientRect(), vh = window.innerHeight;
      if (r.top < vh * 2.2 && r.bottom > -vh) start();
      const span = Math.max(1, r.height - vh);
      const p = calm.current ? 1 : Math.min(1, Math.max(0, -r.top / span));
      want = Math.round(p * (N - 1));
      let s = 0; STEPS.forEach((x, i) => { if (p >= x.at) s = i; });
      setStep(s); draw(false);
    };
    const onScroll = () => { if (!raf) raf = requestAnimationFrame(update); };
    addEventListener("scroll", onScroll, { passive: true }); addEventListener("resize", onScroll);
    update();
    return () => { removeEventListener("scroll", onScroll); removeEventListener("resize", onScroll); cancelAnimationFrame(raf); };
  }, []);

  return (
    <div className={"story" + (calm.current ? " story--calm" : "")} ref={sec}>
      <div className="story__pin">
        <div className="story__text">
          {STEPS.map((s, i) => (
            <div key={s.k} className={"story__step" + (i === step ? " is-on" : "")} aria-hidden={i !== step && !calm.current}>
              <p className="eyebrow2">{s.k}</p>
              <h2>{s.t[0]}<br /><em>{s.t[1]}</em></h2>
              <p className="story__d">{s.d}</p>
              {s.cta && <a className="btn" href="#contact">Book a free demo <span aria-hidden="true">&rarr;</span></a>}
            </div>
          ))}
          <ol className="story__dots" aria-hidden="true">{STEPS.map((s, i) => <li key={s.k} className={i === step ? "is-on" : ""} />)}</ol>
        </div>
        <canvas ref={cv} className="story__canvas" role="img" aria-label="A website, a WhatsApp chat and order bubbles, shown close up one after another as you scroll" />
      </div>
    </div>
  );
}
