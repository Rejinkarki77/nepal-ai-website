import { useEffect, useRef, useState } from "react";

const reduced = () => window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const WORDS = ["Never", "miss", "a", "customer", "message"];
const STATS = [
  ["2", "Live websites built"],
  ["2", "Languages: Nepali and English"],
  ["24/7", "WhatsApp replies"],
  ["Free", "First demo on your menu"],
];

// Pointer-driven tilt: the 3D render and its chips move at different depths.
function useTilt() {
  const ref = useRef(null);
  useEffect(() => {
    const el = ref.current;
    if (!el || reduced() || !matchMedia("(hover: hover)").matches) return;
    let raf = 0;
    const move = (e) => {
      const r = el.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - 0.5;
      const y = (e.clientY - r.top) / r.height - 0.5;
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        el.style.setProperty("--rx", `${(-y * 7).toFixed(2)}deg`);
        el.style.setProperty("--ry", `${(x * 9).toFixed(2)}deg`);
        el.style.setProperty("--px", `${(x * 18).toFixed(1)}px`);
        el.style.setProperty("--py", `${(y * 14).toFixed(1)}px`);
      });
    };
    const leave = () => ["--rx", "--ry", "--px", "--py"].forEach((k) => el.style.removeProperty(k));
    el.addEventListener("pointermove", move);
    el.addEventListener("pointerleave", leave);
    return () => { el.removeEventListener("pointermove", move); el.removeEventListener("pointerleave", leave); cancelAnimationFrame(raf); };
  }, []);
  return ref;
}

export default function Hero() {
  const tilt = useTilt();
  const [on, setOn] = useState(false);
  useEffect(() => { const v = document.querySelector('.hero3d'); if (v && reduced()) { v.pause(); } }, []);
  useEffect(() => { const t = requestAnimationFrame(() => setOn(true)); return () => cancelAnimationFrame(t); }, []);

  return (
    <>
      <div className="blends" aria-hidden="true">
        <i className="blend blend--clay" /><i className="blend blend--sun" /><i className="blend blend--moss" />
      </div>
      <div className="container hero2__grid">
        <div className="hero2__copy">
          <h1 className={on ? "is-in" : ""}>
            {WORDS.map((w, i) => <span key={w}><span className="w" style={{ "--i": i }}>{w}</span>{" "}</span>)}
            <em className="w" style={{ "--i": WORDS.length }}>again.</em>
          </h1>
          <p className="hero2__lead">Beautiful websites. Intelligent WhatsApp replies. Built in Kathmandu for Nepali bakeries, cafes, restaurants, hotels and shops.</p>
          <div className="hero2__actions">
            <a className="btn" href="#work">Explore our work <span aria-hidden="true">&rarr;</span></a>
            <a className="link link--plain" href="#contact">Book a free demo</a>
          </div>
        </div>
        <div className="hero2__visual stage" ref={tilt}>
          <div className="stage__card">
            <video className="hero3d" autoPlay muted loop playsInline preload="auto" poster="/media/hero-3d-poster.webp" width="900" height="630"
              aria-label="A website and a WhatsApp chat floating in 3D: the assistant answers a customer's cake order">
              <source src="/media/hero-3d.webm" type="video/webm" />
            </video>
          </div>
          <span className="chip chip--a">Replies in seconds</span>
          <span className="chip chip--b">Nepali &middot; English</span>
        </div>
      </div>
      <div className="container stats" role="list">
        {STATS.map(([n, l]) => <div role="listitem" key={l}><strong>{n}</strong><span>{l}</span></div>)}
      </div>
    </>
  );
}
