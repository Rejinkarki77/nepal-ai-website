// Loads the voice assistant (about 500 KB) after the page has loaded, and only while the visitor is not scrolling,
// so parsing it never causes a stutter in the hero scene. A tap on the page is also a trigger (not scroll or touch start).
(function () {
  var loaded = false, lastScroll = 0;
  addEventListener('scroll', function () { lastScroll = Date.now(); }, { passive: true });
  function load() {
    if (loaded) return;
    loaded = true;
    var w = document.querySelector('elevenlabs-convai'); if (w) w.setAttribute('variant', 'tiny');
    var s = document.createElement('script');
    s.src = '/vendor/elevenlabs-convai-widget-0.26.0.js';
    s.async = true;
    document.head.appendChild(s);
  }
  function whenCalm() { if (loaded) return; if (Date.now() - lastScroll > 1200) load(); else setTimeout(whenCalm, 1000); }
  function plan() { setTimeout(whenCalm, 5000); }
  if (document.readyState === 'complete') plan(); else addEventListener('load', plan, { once: true });
  addEventListener('keydown', function () { load(); }, { once: true });
})();
