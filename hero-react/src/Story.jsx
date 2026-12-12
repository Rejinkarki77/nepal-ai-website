import { useEffect, useRef, useState } from "react";

const N = 120;                       // frames rendered in Blender, scrubbed by scroll
const SRC = (i) => `/media/scene/s_${String(i).padStart(3, "0")}.webp?v=3`;
const STEPS = [
  { at: 0, hero: true, t: ["Never miss a", "customer message"], em: "again.", d: "Beautiful websites. Intelligent WhatsApp replies. Built in Kathmandu for Nepali bakeries, cafes, restaurants, hotels and shops." },
  { at: 0.14, k: "01 / Your website", t: ["A website that", "looks like you."], d: "Fast on a phone, in Nepali and English. Wave Fitness and Atomy Essence Nepal are live today." },
  { at: 0.34, k: "02 / WhatsApp", t: ["Replies in", "seconds."], d: "Customers ask about prices, menus and delivery. The assistant answers from what you approve, day and night." },
  { at: 0.6, k: "03 / Everything", t: ["Every detail,", "in one place."], d: "Your website, replies in Nepali and English, orders you just confirm, and a person who can take over any chat." },
  { at: 0.86, k: "04 / Start", t: ["Try it on your", "own menu."], d: "Your first demo is free, built on your own menu and prices.", cta: true },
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
    const start = () => { // first frame at once; the rest after the page has finished loading (every 6th first, so scrubbing works early)
      if (started) return; started = true; load(0);
      const order = []; for (let s = 0; s < 6; s++) for (let i = s; i < N; i += 6) order.push(i);
      let k = 0; const pump = () => { for (let j = 0; j < 4 && k < order.length; j++) load(order[k++]); if (k < order.length) setTimeout(pump, 90); };
      const go = () => setTimeout(pump, 700);
      if (document.readyState === "complete") go(); else addEventListener("load", go, { once: true });
    };
    // phones have little memory: keep every 6th frame plus the ones around the current spot decoded, let the rest go (the HTTP cache brings them back)
    const trim = () => {
      imgs.current.forEach((im, i) => { if (im && i % 6 !== 0 && Math.abs(i - want) > 14) { imgs.current[i] = undefined; } });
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
      const s = Math.min(canvas.width / im.naturalWidth * (portrait ? 1.18 : 1), canvas.height / im.naturalHeight);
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
      for (let d = -8; d <= 8; d++) { const j = want + d; if (j >= 0 && j < N && started) load(j); }
      let s = 0; STEPS.forEach((x, i) => { if (p >= x.at) s = i; });
      setStep(s); draw(false); trim();
    };
    const onScroll = () => { if (!raf) raf = requestAnimationFrame(update); };
    addEventListener("scroll", onScroll, { passive: true }); addEventListener("resize", onScroll);
    update();
    return () => { removeEventListener("scroll", onScroll); removeEventListener("resize", onScroll); cancelAnimationFrame(raf); };
  }, []);

  return (
    <>
    <div className={"story" + (calm.current ? " story--calm" : "")} ref={sec}>
      <div className="story__pin">
        <div className="story__text">
          {STEPS.map((s, i) => {
            const Head = s.hero ? "h1" : "h2";
            return (
              <div key={s.t[0]} className={"story__step" + (s.hero ? " story__step--hero" : "") + (i === step ? " is-on" : "")} inert={i !== step && !calm.current}>
                {s.k && <p className="eyebrow2">{s.k}</p>}
                <Head>{s.hero ? <>{s.t[0]} {s.t[1]}</> : <>{s.t[0]}{" "}<br />{s.t[1]}</>}{s.em && <> <em>{s.em}</em></>}</Head>
                <p className="story__d">{s.d}</p>
                {s.hero && <div className="story__actions"><a className="btn" href="#contact">Book a free demo <span aria-hidden="true">&rarr;</span></a><a className="link link--plain" href="#contact">Talk to us</a></div>}
                {s.cta && <a className="btn" href="#contact">Book a free demo <span aria-hidden="true">&rarr;</span></a>}
              </div>
            );
          })}
          <ol className="story__dots" aria-hidden="true">{STEPS.map((s, i) => <li key={i} className={i === step ? "is-on" : ""} />)}</ol>
        </div>
        <canvas ref={cv} className="story__canvas" role="img" aria-label="Eight glass screens (our websites, a WhatsApp chat, an order, Nepali and English, 24/7 replies, the free demo) that stack, fan out, circle and line up as you scroll" />
      </div>
    </div>
    <div className="container stats" role="list">
      {[["2", "Live websites built"], ["2", "Languages: Nepali and English"], ["24/7", "WhatsApp replies"], ["Free", "First demo on your menu"]].map(([n, l]) => <div role="listitem" key={l}><strong>{n}</strong><span>{l}</span></div>)}
    </div>
    </>
  );
}
