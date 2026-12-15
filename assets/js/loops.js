/* Causal loop atlas: draws each diagram in causal-loops.html and in the presentations under decks/ from the data-cl JSON written by build.py (source: content/loops.py).
   Arrows are quadratic curves clipped to the node boxes; a signed arrow carries a + or − badge near its head.
   Every drawn part carries data-n (node), data-e (arrow "from>to") or data-l (loop tag) so loopdeck.js can light it up. */
(function () {
  var NS = 'http://www.w3.org/2000/svg';
  function mk(t, a, p) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function inside(b, p, pad) { return Math.abs(p[0] - b.x) <= b.w / 2 + pad && Math.abs(p[1] - b.y) <= b.h / 2 + pad; }
  function draw(host) {
    var d = JSON.parse(host.dataset.cl);
    host.textContent = '';
    var svg = mk('svg', { viewBox: '0 0 ' + d.w + ' ' + d.h, role: 'img', 'aria-label': d.alt, 'class': 'cl-svg' }, host);
    var gE = mk('g', {}, svg), gN = mk('g', {}, svg), gS = mk('g', {}, svg), B = {};
    Object.keys(d.n).forEach(function (k) {
      var v = d.n[k], x = v[0], y = v[1], lines = v[2].split('\n');
      var w = Math.max.apply(null, lines.map(function (s) { return s.length; })) * 7.5 + 26, h = lines.length * 18 + 14;
      B[k] = { x: x, y: y, w: w, h: h };
      var g = mk('g', { 'class': 'cl-node ' + (v[3] ? 'cl-ext' : ''), 'data-n': k }, gN);
      mk('rect', { x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 8 }, g);
      lines.forEach(function (s, i) { mk('text', { x: x, y: y - (lines.length - 1) * 9 + i * 18 + 5, 'text-anchor': 'middle' }, g).textContent = s; });
    });
    d.e.forEach(function (e) {
      var A = B[e[0]], Z = B[e[1]], s = e[2], c = e[3] || 0, o = e[4] || {}, ek = e[0] + '>' + e[1];
      var dx = Z.x - A.x, dy = Z.y - A.y;
      var cx = (A.x + Z.x) / 2 + dy * c, cy = (A.y + Z.y) / 2 - dx * c;
      function pt(t) { var u = 1 - t; return [u * u * A.x + 2 * t * u * cx + t * t * Z.x, u * u * A.y + 2 * t * u * cy + t * t * Z.y]; }
      var t0 = 0, t1 = 1, i;
      for (i = 0; i <= 400; i++) { if (inside(A, pt(i / 400), 2)) t0 = i / 400; else break; }
      for (i = 400; i >= 0; i--) { if (inside(Z, pt(i / 400), 4)) t1 = i / 400; else break; }
      var P = []; for (i = 0; i <= 40; i++) P.push(pt(t0 + (t1 - t0) * i / 40));
      var cls = s === '+' ? 'pos' : s === '-' ? 'neg' : 'neu';
      mk('path', { d: 'M' + P.slice(0, 40).map(function (p) { return p[0].toFixed(1) + ' ' + p[1].toFixed(1); }).join('L'), 'class': 'cl-e ' + cls + (o.d ? ' dsh' : ''), 'data-e': ek }, gE);
      var tip = P[40], q = P[38], ux = tip[0] - q[0], uy = tip[1] - q[1], ul = Math.hypot(ux, uy); ux /= ul; uy /= ul;
      var bx = tip[0] - ux * 11, by = tip[1] - uy * 11;
      mk('polygon', { points: [tip[0], tip[1], bx - uy * 5, by + ux * 5, bx + uy * 5, by - ux * 5].map(function (n) { return n.toFixed(1); }).join(' '), 'class': 'cl-h ' + cls, 'data-e': ek }, gE);
      if (s === '+' || s === '-') {
        var m = P[33], m2 = P[34], tx = m2[0] - m[0], ty = m2[1] - m[1], tl = Math.hypot(tx, ty);
        var sx = m[0] + ty / tl * 13, sy = m[1] - tx / tl * 13;
        var g = mk('g', { 'class': 'cl-sg ' + cls, 'data-e': ek }, gS); mk('circle', { cx: sx, cy: sy, r: 9 }, g);
        mk('text', { x: sx, y: sy + 5 }, g).textContent = s === '+' ? '+' : '−';
      }
      if (o.l) {
        var mid = P[20], lw = o.l.length * 6.7 + 12;
        var lg = mk('g', { 'class': 'cl-lab', 'data-e': ek }, gS);
        mk('rect', { x: mid[0] - lw / 2, y: mid[1] - 10, width: lw, height: 20, rx: 4, 'class': 'cl-elb' }, lg);
        mk('text', { x: mid[0], y: mid[1] + 4, 'class': 'cl-el' }, lg).textContent = o.l;
      }
    });
    (d.l || []).forEach(function (l) {
      var g = mk('g', { 'class': 'cl-lp ' + l[0].charAt(0), 'data-l': l[0] }, gS); mk('circle', { cx: l[1], cy: l[2], r: 15 }, g);
      mk('text', { x: l[1], y: l[2] + 4.5 }, g).textContent = l[0];
    });
  }
  Array.prototype.forEach.call(document.querySelectorAll('.cl-fig[data-cl]'), draw);
})();
