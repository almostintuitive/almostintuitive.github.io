// Shared canvas runner: crisp on any screen, eases the pointer, sleeps off-screen,
// and holds a single still frame for people who prefer reduced motion.
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const smooth = (a, b, v) => { v = clamp((v - a) / (b - a)); return v * v * (3 - 2 * v); };
const mix = (a, b, t) => a + (b - a) * t;

function op(selector, draw, home = [.7, .5]) {
  const c = document.querySelector(selector), x = c.getContext('2d');
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const p = { x: home[0], y: home[1] }, goal = { ...p };
  let w = 0, h = 0, seen = true, last = -1e9;
  const paint = t => {
    if (!w || !h) return;
    x.setTransform(c.width / w, 0, 0, c.height / h, 0, 0);
    x.globalCompositeOperation = 'source-over';
    x.clearRect(0, 0, w, h);
    draw(x, w, h, t, p);
  };
  const size = () => {
    w = c.clientWidth; h = c.clientHeight;
    const d = Math.min(devicePixelRatio || 1, 2);
    c.width = Math.round(w * d); c.height = Math.round(h * d);
    paint(still ? 0 : performance.now() / 1000);
  };
  new ResizeObserver(size).observe(c);
  if (still) return { repaint: size };
  new IntersectionObserver(e => { seen = e[0].isIntersecting; }).observe(c);
  addEventListener('pointermove', e => {
    if (e.pointerType === 'touch') return;
    const r = c.getBoundingClientRect();
    goal.x = (e.clientX - r.left) / r.width; goal.y = clamp((e.clientY - r.top) / r.height, 0, 1);
    last = performance.now();
  });
  const loop = ms => {
    const t = ms / 1000;
    if (ms - last > 4000) { goal.x = home[0] + .035 * Math.sin(t * .5); goal.y = home[1] + .05 * Math.cos(t * .37); }
    p.x += (goal.x - p.x) * .06; p.y += (goal.y - p.y) * .06;
    if (seen) paint(t);
    requestAnimationFrame(loop);
  };
  requestAnimationFrame(loop);
  return { repaint: size };
}
