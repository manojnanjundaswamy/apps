// The small arrow puzzle on the front page. Every arrow can always be freed: the board is made backwards.
(() => {
  const box = document.getElementById('toy'); if (!box) return;
  const cv = box.querySelector('canvas'), c = cv.getContext('2d'), done = box.querySelector('.done');
  const N = 7, still = matchMedia('(prefers-reduced-motion: reduce)').matches, D = [[1, 0], [0, 1], [-1, 0], [0, -1]];
  const lion = new Image(); lion.src = box.dataset.lion;
  let arrows, t0 = 0, won = 0, busy = false;

  // Placed last, freed first: an arrow is only put where its way out is clear of those placed after it.
  function make() {
    const at = new Map(), key = (x, y) => x + ',' + y; arrows = [];
    const free = (x, y, d) => { for (x += D[d][0], y += D[d][1]; x >= 0 && y >= 0 && x < N && y < N; x += D[d][0], y += D[d][1]) if (at.has(key(x, y))) return false; return true; };
    for (let tries = 0; tries < 900 && at.size < N * N; tries++) {
      const d = Math.random() * 4 | 0, len = 2 + (Math.random() * 3 | 0), hx = Math.random() * N | 0, hy = Math.random() * N | 0, cells = [];
      let x = hx, y = hy, back = (d + 2) % 4;
      for (let i = 0; i < len; i++) {
        if (x < 0 || y < 0 || x >= N || y >= N || at.has(key(x, y)) || cells.some(q => q[0] === x && q[1] === y)) break;
        cells.push([x, y]); if (i > 0 && Math.random() < .45) { const turn = (back + (Math.random() < .5 ? 1 : 3)) % 4; if (turn !== d) back = turn; }
        x += D[back][0]; y += D[back][1];
      }
      if (cells.length < 2) continue;
      // It must not stand in its own way.
      const own = new Set(cells.map(q => key(...q))); let ok = true;
      for (let a = hx + D[d][0], b = hy + D[d][1]; a >= 0 && b >= 0 && a < N && b < N; a += D[d][0], b += D[d][1]) if (own.has(key(a, b))) ok = false;
      if (!ok || !free(hx, hy, d)) continue;
      const a = { cells, d, go: 0, no: 0, gone: false }; arrows.push(a); cells.forEach(q => at.set(key(...q), a));
    }
    if (arrows.length < 11) return make();
    won = 0; done.hidden = true; draw(0);
  }
  const blocked = a => { let [x, y] = a.cells[0]; const [dx, dy] = D[a.d]; for (x += dx, y += dy; x >= 0 && y >= 0 && x < N && y < N; x += dx, y += dy) if (arrows.some(b => b !== a && !b.gone && b.cells.some(q => q[0] === x && q[1] === y))) return true; return false; };

  function draw(now) {
    const s = cv.width, m = s * .11, u = (s - 2 * m) / (N - 1); c.clearRect(0, 0, s, s);
    const left = arrows.filter(a => !a.gone).length, show = won ? Math.min(1, (now - won) / 700) : 0;
    if (lion.complete && lion.naturalWidth) { const w = s * .84, h = w * lion.naturalHeight / lion.naturalWidth; c.globalAlpha = show; c.drawImage(lion, (s - w) / 2, (s - h) / 2 - s * .05 * show, w, h); c.globalAlpha = 1; }
    if (!won) for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { c.fillStyle = '#26356B'; c.beginPath(); c.arc(m + x * u, m + y * u, s * .0055, 0, 7); c.fill(); }
    c.lineWidth = u * .17; c.lineCap = c.lineJoin = 'round'; let move = false;
    for (const a of arrows) {
      if (a.gone) continue;
      const p = a.cells.map(q => [m + q[0] * u, m + q[1] * u]); let slide = 0, off = 0;
      if (a.go) { const k = Math.min(1, (now - a.go) / 520); slide = k * k * (N + 3) * u; move = true; if (k >= 1) { a.gone = true; if (left === 1) won = now; continue; } }
      if (a.no) { const k = (now - a.no) / 320; if (k < 1) { off = Math.sin(k * 18) * u * .09 * (1 - k); move = true; } else a.no = 0; }
      // The tail follows the head along its own path, as string does.
      const [dx, dy] = D[a.d], path = [[p[0][0] + dx * slide, p[0][1] + dy * slide], ...p]; let len = (p.length - 1) * u; const pts = [path[0]];
      for (let i = 1; i < path.length && len > 0; i++) { const [ax, ay] = path[i - 1], [bx, by] = path[i], l = Math.hypot(bx - ax, by - ay); if (l < .01) continue; const f = Math.min(1, len / l); pts.push([ax + (bx - ax) * f, ay + (by - ay) * f]); len -= l; }
      c.strokeStyle = c.fillStyle = a.no ? '#FF8E7B' : a.go ? '#7FE3C4' : '#F6F0DE'; c.save(); c.translate(dx ? off : 0, dy ? off : 0);
      c.beginPath(); pts.forEach((q, i) => i ? c.lineTo(...q) : c.moveTo(...q)); c.stroke();
      const h = u * .36, [hx, hy] = pts[0]; c.beginPath(); c.moveTo(hx + dx * h, hy + dy * h); c.lineTo(hx - dy * h * .82 - dx * h * .3, hy + dx * h * .82 - dy * h * .3); c.lineTo(hx + dy * h * .82 - dx * h * .3, hy - dx * h * .82 - dy * h * .3); c.closePath(); c.fill(); c.restore();
    }
    if (won && show >= 1) { done.hidden = false; busy = false; return; }
    if (move || won) requestAnimationFrame(draw); else busy = false;
  }
  const kick = () => { if (!busy) { busy = true; requestAnimationFrame(draw); } };
  cv.addEventListener('pointerdown', e => {
    const r = cv.getBoundingClientRect(), s = r.width, m = s * .11, u = (s - 2 * m) / (N - 1), x = (e.clientX - r.left - m) / u, y = (e.clientY - r.top - m) / u;
    let best = null, near = .62; for (const a of arrows) if (!a.gone && !a.go) for (const q of a.cells) { const d = Math.hypot(q[0] - x, q[1] - y); if (d < near) { near = d; best = a; } }
    if (!best) return; if (blocked(best)) best.no = performance.now(); else { best.go = performance.now() - (still ? 500 : 0); } kick();
  });
  box.querySelector('.again').addEventListener('click', make); lion.onload = () => kick(); make();
  window.__toy = { solve() { const a = arrows.find(a => !a.gone && !a.go && !blocked(a)); if (a) { a.go = performance.now(); kick(); } return arrows.filter(a => !a.gone && !a.go).length; } };
})();
