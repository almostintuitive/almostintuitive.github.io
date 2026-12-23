// The cube lattice behind every page. Each hexagon is one cube: three faces around a centre.
// Turning those faces half a circle makes the same cube read as hollow instead of solid.
{
  const warm = ['#ffc9ae', '#f0502a', '#8e1530'], cool = ['#ffffff', '#3d7fd0', '#16255e'];
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const smooth = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };

  // Where the big hexagon sits, and how many cubes from its centre to its edge.
  const places = {
    hero: (w, h, phone) => phone ? { n: 6, r: w * .47, x: w / 2, y: h / 2 } : { n: 6, r: Math.min(h * .56, w * .34), x: w * .7, y: h / 2 },
    lead: (w, h, phone) => phone ? { n: 6, r: w * .47, x: w / 2, y: h - w * .02 } : { n: 6, r: w * .27, x: w * .84, y: h * .5 },
    dome: (w, h) => ({ n: 9, r: w * .56, x: w / 2, y: h + w * .3 }),
  };

  const draw = (c, w, h, t, { n, r: R, x: cx, y: cy }, px, py) => {
    const s = R / (n * 1.5 + 1), wide = Math.sqrt(3) * s;
    const swell = (a, b) => {
      const d = Math.hypot(a, b) / (R * 1.02);
      const m = d > 0 && d < 1 ? .2 + .8 * Math.sin(d * Math.PI / 2) / d : 1;
      return [cx + a * m, cy + b * m];
    };
    for (let q = -n; q <= n; q++) for (let r = Math.max(-n, -q - n); r <= Math.min(n, n - q); r++) {
      const mx = wide * (r + q / 2), my = s * 1.5 * q, at = swell(mx, my);
      if (at[0] < -s * 3 || at[0] > w + s * 3 || at[1] < -s * 3 || at[1] > h + s * 3) continue;
      const ring = Math.max(Math.abs(q), Math.abs(r), Math.abs(q + r));
      const near = smooth(R * .34, R * .12, Math.hypot(at[0] - px, at[1] - py));
      const wave = smooth(.55, .95, Math.sin(t * .45 - ring * .5));
      const turn = Math.max(near, wave) * Math.PI, size = s * (1 - .22 * Math.sin(turn)), set = ring % 4 < 2 ? warm : cool;
      for (let f = 0; f < 3; f++) {
        c.beginPath(); c.moveTo(...swell(mx, my));
        for (let v = 0; v < 3; v++) {
          const a = turn + (f * 2 + v) * Math.PI / 3 - Math.PI * 5 / 6;
          c.lineTo(...swell(mx + Math.cos(a) * size, my + Math.sin(a) * size));
        }
        c.closePath(); c.fillStyle = c.strokeStyle = set[f]; c.lineWidth = .8; c.fill(); c.stroke();
      }
    }
  };

  document.querySelectorAll('canvas[data-kepler]').forEach(el => {
    const c = el.getContext('2d'), place = places[el.dataset.kepler];
    let w = 0, h = 0, seen = false, running = false, at = null, x = 0, y = 0, goal = null;
    const paint = ms => {
      if (!w || !h) return;
      const t = still ? 0 : ms / 1000, home = { x: at.x + w * .035 * Math.sin(t * .5), y: at.y + h * .05 * Math.cos(t * .37) };
      const to = goal && ms - goal.ms < 4000 ? goal : home;
      x += (to.x - x) * .06; y += (to.y - y) * .06;
      c.setTransform(el.width / w, 0, 0, el.height / h, 0, 0); c.clearRect(0, 0, w, h);
      draw(c, w, h, t, at, x, y);
    };
    const loop = ms => { if (!seen) { running = false; return; } paint(ms); requestAnimationFrame(loop); };
    new ResizeObserver(() => {
      w = el.clientWidth; h = el.clientHeight;
      const d = Math.min(devicePixelRatio || 1, 2);
      el.width = Math.round(w * d); el.height = Math.round(h * d);
      at = place(w, h, innerWidth <= 760); x = at.x; y = at.y;
      paint(performance.now());
    }).observe(el);
    if (still) return;
    new IntersectionObserver(e => {
      seen = e[e.length - 1].isIntersecting;
      if (seen && !running) { running = true; requestAnimationFrame(loop); }
    }).observe(el);
    addEventListener('pointermove', e => {
      if (e.pointerType === 'touch') return;
      const b = el.getBoundingClientRect();
      goal = { x: e.clientX - b.left, y: e.clientY - b.top, ms: performance.now() };
    });
  });
}
