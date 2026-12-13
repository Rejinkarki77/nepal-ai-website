/* The slow 3D piece behind the headline. "sculpture" on the home page, "lattice" on the inner pages.
   It stops when it is off screen or the tab is hidden, and stays still for people who ask for less motion. */
import {
  AmbientLight, BoxGeometry, BufferGeometry, DirectionalLight, EdgesGeometry, Group, IcosahedronGeometry, Line, LineBasicMaterial, LineSegments,
  Mesh, MeshPhysicalMaterial, OctahedronGeometry, PerspectiveCamera, PointLight, Scene, Vector3, WebGLRenderer
} from "three";

const line = (color, opacity) => new LineBasicMaterial({ color, transparent: true, opacity });
const glass = (emissiveIntensity, roughness) => new MeshPhysicalMaterial({ color: 0xffffff, emissive: 0xeff6ff, emissiveIntensity, roughness, metalness: 0.08, clearcoat: 1, clearcoatRoughness: 0.12, transparent: true, opacity: 0.92, flatShading: true });
const edges = (geometry, color, opacity) => new LineSegments(new EdgesGeometry(geometry), line(color, opacity));
function ring(radius, segments, color, opacity) {
  const points = Array.from({ length: segments + 1 }, (_, i) => { const a = (i / segments) * Math.PI * 2; return new Vector3(Math.cos(a) * radius, 0, Math.sin(a) * radius); });
  return new Line(new BufferGeometry().setFromPoints(points), line(color, opacity));
}

export default async function sculpture(container, variant) {
  let renderer;
  try { renderer = new WebGLRenderer({ antialias: true, alpha: true }); } catch { return; } // no WebGL: the page keeps its soft blue background
  const scene = new Scene(), camera = new PerspectiveCamera(40, 1, 0.1, 100), root = new Group(), inner = new Group();
  camera.position.set(0, 0.15, 7.2);
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 1.5));
  renderer.setClearColor(0x000000, 0);
  container.append(renderer.domElement);

  const key = new DirectionalLight(0xf8fafc, 2), rim = new PointLight(0x3b82f6, 3.2, 18), fill = new PointLight(0xe2e8f0, 1.5, 16);
  key.position.set(4, 5, 5); rim.position.set(-4, -2, 3); fill.position.set(3, -3, -2);
  scene.add(root, new AmbientLight(0xffffff, 1.15), key, rim, fill);

  let frame, ringA, ringB;
  if (variant === "sculpture") {
    const core = new IcosahedronGeometry(1.42, 1), wire = edges(core, 0x2563eb, 0.52);
    wire.scale.setScalar(1.004);
    inner.add(new Mesh(core, glass(0.4, 0.22)), wire);
    frame = edges(new OctahedronGeometry(2.08, 0), 0x60a5fa, 0.36);
    ringA = ring(2.45, 96, 0x2563eb, 0.28); ringA.rotation.set(Math.PI * 0.36, 0, Math.PI * 0.12);
    ringB = ring(2.82, 112, 0xcbd5e1, 0.8); ringB.rotation.set(-Math.PI * 0.28, Math.PI * 0.18, 0);
    root.add(inner, frame, ringA, ringB);
  } else {
    [[1.05, 0x2563eb, 0.52], [1.55, 0x60a5fa, 0.38], [2.05, 0xcbd5e1, 0.85]].forEach(([size, color, opacity], i) => {
      const box = edges(new BoxGeometry(size, size, size), color, opacity); box.rotation.set(i * 0.22, i * 0.38, i * 0.12); inner.add(box);
    });
    inner.add(new Mesh(new OctahedronGeometry(0.68, 0), glass(0.45, 0.18)));
    ringA = ring(2.05, 96, 0x2563eb, 0.26); ringA.rotation.set(Math.PI * 0.42, Math.PI * 0.16, 0);
    root.add(inner, ringA);
  }

  let time = 0, last = 0, id = 0, seen = false;
  const pointer = { x: 0, y: 0 }, still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const draw = () => renderer.render(scene, camera);
  const layout = () => {
    const w = container.clientWidth || 1, h = container.clientHeight || 1;
    camera.aspect = w / h; camera.updateProjectionMatrix(); renderer.setSize(w, h, false);
    const beside = getComputedStyle(container).position === "absolute"; // phones and tablets give it its own space under the text
    root.position.x = beside ? 1.95 : 0; root.scale.setScalar(beside ? 1 : 0.78);
    draw();
  };
  const tick = (now) => {
    const step = Math.min((now - last) / 1000, 0.05); last = now; time += step;
    const ease = 1 - Math.pow(0.96, step * 60); // same follow speed on 60 Hz and 120 Hz screens
    root.rotation.y += (pointer.x * 0.32 - root.rotation.y) * ease;
    root.rotation.x += (pointer.y * 0.2 - root.rotation.x) * ease;
    root.position.y = Math.sin(time * 0.65) * 0.08;
    inner.rotation.set(Math.sin(time * 0.35) * 0.08, time * 0.14, 0);
    if (frame) frame.rotation.set(0, -time * 0.09, time * 0.05);
    ringA.rotation.z += 0.072 * step; if (ringB) ringB.rotation.z -= 0.054 * step;
    draw(); id = requestAnimationFrame(tick);
  };
  const run = () => {
    cancelAnimationFrame(id); id = 0;
    if (seen && !document.hidden && !still) { last = performance.now(); id = requestAnimationFrame(tick); }
  };
  await renderer.compileAsync(scene, camera); // prepares the materials in the background, so the page never freezes
  layout(); container.classList.add("is-ready");
  new ResizeObserver(layout).observe(container);
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; run(); }).observe(container);
  document.addEventListener("visibilitychange", run);
  addEventListener("pointermove", (e) => {
    const r = container.getBoundingClientRect(), to = (v, a, n) => Math.max(-1, Math.min(1, ((v - a) / n) * 2 - 1));
    pointer.x = to(e.clientX, r.left, r.width || 1); pointer.y = to(e.clientY, r.top, r.height || 1);
  }, { passive: true });
}
