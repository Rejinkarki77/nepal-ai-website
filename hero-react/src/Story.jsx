import { useEffect, useRef, useState } from "react";

/* The 3D scene is rendered in Blender: 120 frames, of which every second one is shipped (61 key frames).
   Scrolling picks the two key frames around the scroll position and cross-fades them, so it looks smooth
   with half the data. Frames are decoded off the main thread (createImageBitmap) and never thrown away. */
const N = 120;
const KEYS = [...Array.from({ length: 60 }, (_, i) => i * 2), 119];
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
  const [step, setStep] = useState(0);
  const calm = useRef(reduced());

  useEffect(() => {
    const section = sec.current, canvas = cv.current, ctx = canvas.getContext("2d");
    const small = window.innerWidth <= 860;                      // phones get smaller pictures
    const url = (k) => `/media/scene2/${small ? "m" : "d"}_${String(k).padStart(3, "0")}.webp?v=1`;
    const bmp = {};                                              // key frame -> decoded ImageBitmap
    const asked = new Set();
    let started = false, raf = 0, pos = calm.current ? N - 1 : 0, lastKey = "", cw = 0, ch = 0, top = 0, span = 1, stepNow = -1;

    const fetchKey = (k) => {
      if (asked.has(k)) return; asked.add(k);
      fetch(url(k)).then((r) => r.blob()).then((b) => createImageBitmap(b)).then((b) => { bmp[k] = b; lastKey = ""; schedule(); }).catch(() => asked.delete(k));
    };
    const startLoading = () => { // frame 0 at once; the rest after the page finished loading, spread out, coarse frames first
      if (started) return; started = true; fetchKey(0);
      const rest = KEYS.filter((k) => k !== 0);
      const order = [...rest.filter((k) => k % 12 === 0), ...rest.filter((k) => k % 12 !== 0 && k % 4 === 0), ...rest.filter((k) => k % 4 !== 0)];
      let i = 0; const pump = () => { for (let j = 0; j < 3 && i < order.length; j++) fetchKey(order[i++]); if (i < order.length) setTimeout(pump, 80); };
      const go = () => setTimeout(pump, 500);
      if (document.readyState === "complete") go(); else addEventListener("load", go, { once: true });
    };
    const nearestLoaded = (k) => { for (let d = 0; d < N; d++) { if (bmp[k - d]) return k - d; if (bmp[k + d]) return k + d; } return -1; };
    const layout = () => { // read the page geometry once per resize, never during scrolling
      const r = canvas.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, small ? 1.5 : 1.75);
      cw = Math.round(r.width * dpr); ch = Math.round(r.height * dpr);
      if (canvas.width !== cw || canvas.height !== ch) { canvas.width = cw; canvas.height = ch; }
      top = section.getBoundingClientRect().top + window.scrollY; span = Math.max(1, section.offsetHeight - window.innerHeight); lastKey = "";
    };
    const draw = () => {
      raf = 0;
      const lo = Math.min(118, Math.floor(pos / 2) * 2), hi = lo + 2 > 118 ? 119 : lo + 2;
      const raw = Math.min(1, Math.max(0, (pos - lo) / (hi - lo)));
      const t = Math.min(1, Math.max(0, (raw - 0.35) / 0.3)); // short cross-fade in the middle only, so a fast move never shows two ghost copies for long
      const a = nearestLoaded(lo), b = bmp[hi] ? hi : a;
      const key = a + "|" + b + "|" + t.toFixed(2) + "|" + cw;
      if (key === lastKey || a < 0) return; lastKey = key;
      ctx.clearRect(0, 0, cw, ch);
      const im = bmp[a], portrait = cw < ch * 1.15;
      const s = Math.min(cw / im.width * (portrait ? 1.18 : 1), ch / im.height), w = im.width * s, h = im.height * s, x = (cw - w) / 2, y = (ch - h) / 2;
      ctx.globalAlpha = 1; ctx.drawImage(im, x, y, w, h);
      if (b !== a && t > 0.02) { ctx.globalAlpha = t; ctx.drawImage(bmp[b], x, y, w, h); ctx.globalAlpha = 1; }
    };
    function schedule() { if (!raf) raf = requestAnimationFrame(draw); }
    const onScroll = () => {
      const p = calm.current ? 1 : Math.min(1, Math.max(0, (window.scrollY - top) / span));
      pos = p * (N - 1);
      if (window.scrollY > top - window.innerHeight * 2.2) startLoading();
      let s = 0; for (let i = 0; i < STEPS.length; i++) if (p >= STEPS[i].at) s = i;
      if (s !== stepNow) { stepNow = s; setStep(s); }
      schedule();
    };
    const onResize = () => { layout(); onScroll(); };
    layout(); startLoading(); onScroll();
    const ro = "ResizeObserver" in window ? new ResizeObserver(onResize) : null; ro && ro.observe(canvas);
    addEventListener("scroll", onScroll, { passive: true }); addEventListener("resize", onResize);
    addEventListener("load", onResize, { once: true });
    return () => { removeEventListener("scroll", onScroll); removeEventListener("resize", onResize); ro && ro.disconnect(); cancelAnimationFrame(raf); Object.values(bmp).forEach((b) => b.close && b.close()); };
  }, []);

  return (
    <>
    <div className={"story" + (calm.current ? " story--calm" : "")} ref={sec}>
      <div className="story__pin">
        <div className="story__text">
          {STEPS.map((s, i) => {
            const Head = s.hero ? "h1" : "h2";
            return (
              <div key={i} className={"story__step" + (s.hero ? " story__step--hero" : "") + (i === step ? " is-on" : "")} inert={i !== step && !calm.current}>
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
