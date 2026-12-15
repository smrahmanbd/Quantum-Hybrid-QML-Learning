/* Quantum computing and hybrid QML explorers. Numerical cores are in core.js (window.QML). All data are synthetic teaching data. */
(function () {
  "use strict";
  const NS = "http://www.w3.org/2000/svg";
  const css = (v) => getComputedStyle(document.documentElement).getPropertyValue(v).trim();
  const fmt = (x, d = 0) => (isFinite(x) ? Number(x).toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d }) : "–");
  const h = (tag, attrs = {}, ...kids) => {
    const e = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) {
      if (k === "class") e.className = v; else if (k === "html") e.innerHTML = v;
      else if (k.startsWith("on")) e.addEventListener(k.slice(2), v); else e.setAttribute(k, v);
    }
    kids.flat().forEach((c) => c != null && e.append(c.nodeType ? c : document.createTextNode(c)));
    return e;
  };
  function slider(label, { min, max, step = 1, value, unit = "", digits = 0, hint }, onChange) {
    const out = h("output");
    const inp = h("input", { type: "range", min, max, step, value, "aria-label": label });
    const show = () => (out.textContent = fmt(+inp.value, digits) + unit);
    inp.addEventListener("input", () => { show(); onChange(); });
    show();
    const wrap = h("div", { class: "ctrl" }, h("label", {}, h("span", {}, label), out), inp, hint ? h("div", { class: "hint" }, hint) : null);
    wrap.get = () => +inp.value; wrap.set = (v) => { inp.value = v; show(); };
    return wrap;
  }
  function select(label, options, value, onChange) {
    const s = h("select", { "aria-label": label }, options.map(([v, t]) => h("option", { value: v }, t)));
    s.value = value; s.addEventListener("change", onChange);
    const wrap = h("div", { class: "ctrl" }, h("label", {}, h("span", {}, label)), s);
    wrap.get = () => s.value; return wrap;
  }
  function readout(items) {
    const box = h("div", { class: "readout" });
    const cells = items.map(([k, label]) => { const b = h("b"); const d = h("div", {}, b, h("span", {}, label)); box.append(d); return [k, b, d]; });
    box.set = (k, v, hot) => { const c = cells.find((x) => x[0] === k); if (c) { c[1].textContent = v; c[2].classList.toggle("hot", !!hot); } };
    return box;
  }
  function layout(el, controls, view, intro) {
    el.innerHTML = "";
    const w = h("div", { class: "widget" });
    if (intro) w.append(h("p", { class: "muted" }, intro));
    w.append(h("div", { class: "wgrid" }, h("div", {}, controls), h("div", {}, view)));
    el.append(w);
    return w;
  }
  // ---- SVG charts ----
  function svg(w, hgt) { const s = document.createElementNS(NS, "svg"); s.setAttribute("viewBox", `0 0 ${w} ${hgt}`); s.setAttribute("class", "chart"); s.setAttribute("role", "img"); return s; }
  function el(tag, attrs, parent) { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.append(e); return e; }
  function niceMax(v) { if (v <= 0) return 1; const p = Math.pow(10, Math.floor(Math.log10(v))); const m = v / p; return (m <= 1 ? 1 : m <= 2 ? 2 : m <= 2.5 ? 2.5 : m <= 5 ? 5 : 10) * p; }
  function colors() { return [css("--c1"), css("--c2"), css("--c3"), css("--c4")]; }
  /** line chart: xs numeric, series [{name, values, color, dash}] */
  function lineChart(target, { xs, series, xTitle, yTitle, yMax, yMin = 0, label, vline, hline, area }) {
    const W = 640, H = 340, L = 58, R = 16, T = 16, B = 46;
    const s = svg(W, H); if (label) s.setAttribute("aria-label", label);
    const all = series.flatMap((x) => x.values).filter(isFinite);
    const top = yMax != null ? yMax : niceMax(Math.max(...all, hline ? hline.y : 0) * 1.05);
    const x0 = xs[0], x1 = xs[xs.length - 1];
    const X = (x) => L + ((x - x0) / (x1 - x0 || 1)) * (W - L - R), Y = (y) => T + (1 - (y - yMin) / (top - yMin)) * (H - T - B);
    const g = el("g", { class: "grid" }, s);
    for (let i = 0; i <= 4; i++) { const v = yMin + ((top - yMin) * i) / 4; el("line", { x1: L, x2: W - R, y1: Y(v), y2: Y(v) }, g); const t = el("text", { x: L - 8, y: Y(v) + 4, "text-anchor": "end" }, s); t.textContent = fmt(v, top - yMin < 5 ? 1 : 0); }
    const ticks = 6; for (let i = 0; i <= ticks; i++) { const v = x0 + ((x1 - x0) * i) / ticks; const t = el("text", { x: X(v), y: H - B + 18, "text-anchor": "middle" }, s); t.textContent = x0 >= 1800 && x1 <= 2300 ? String(Math.round(v)) : fmt(v, Math.abs(x1 - x0) < 10 ? 1 : 0); }
    el("line", { x1: L, x2: W - R, y1: Y(yMin), y2: Y(yMin), class: "axis" }, s);
    if (xTitle) { const t = el("text", { x: (L + W - R) / 2, y: H - 6, "text-anchor": "middle", class: "ttl" }, s); t.textContent = xTitle; }
    if (yTitle) { const t = el("text", { x: 14, y: (T + H - B) / 2, "text-anchor": "middle", transform: `rotate(-90 14 ${(T + H - B) / 2})`, class: "ttl" }, s); t.textContent = yTitle; }
    const cs = colors();
    if (hline) { el("line", { x1: L, x2: W - R, y1: Y(hline.y), y2: Y(hline.y), stroke: css("--orange"), "stroke-dasharray": "6 5", "stroke-width": 2 }, s); const t = el("text", { x: W - R - 4, y: Y(hline.y) - 6, "text-anchor": "end" }, s); t.textContent = hline.label; t.style.fill = css("--orange"); }
    if (vline) { el("line", { x1: X(vline.x), x2: X(vline.x), y1: T, y2: H - B, stroke: css("--muted"), "stroke-dasharray": "4 4" }, s); const t = el("text", { x: X(vline.x) + 4, y: T + 12 }, s); t.textContent = vline.label; }
    series.forEach((se, i) => {
      const c = se.color || cs[i % 4];
      const pts = xs.map((x, j) => [X(x), Y(Math.max(yMin, Math.min(top, se.values[j])))]).filter((p, j) => isFinite(se.values[j]));
      if (area && i === 0) el("path", { d: `M${pts[0][0]},${Y(yMin)} ` + pts.map((p) => `L${p[0]},${p[1]}`).join(" ") + ` L${pts[pts.length - 1][0]},${Y(yMin)} Z`, fill: c, opacity: 0.15 }, s);
      el("path", { d: pts.map((p, k) => (k ? "L" : "M") + p[0] + "," + p[1]).join(" "), fill: "none", stroke: c, "stroke-width": 3, "stroke-dasharray": se.dash || "", "stroke-linejoin": "round" }, s);
    });
    target.innerHTML = "";
    if (series.length > 1) target.append(legend(series));
    target.append(s);
  }
  function barChart(target, { labels, values, colorsFor, yTitle, yMax, digits = 0, label, suffix = "" }) {
    const W = 640, H = 300, L = 58, R = 16, T = 24, B = 40;
    const s = svg(W, H); if (label) s.setAttribute("aria-label", label);
    const top = yMax != null ? yMax : niceMax(Math.max(...values, 0) * 1.1);
    const Y = (y) => T + (1 - y / top) * (H - T - B);
    const g = el("g", { class: "grid" }, s);
    for (let i = 0; i <= 4; i++) { const v = (top * i) / 4; el("line", { x1: L, x2: W - R, y1: Y(v), y2: Y(v) }, g); const t = el("text", { x: L - 8, y: Y(v) + 4, "text-anchor": "end" }, s); t.textContent = fmt(v, top < 5 ? 1 : 0); }
    const n = values.length, bw = ((W - L - R) / n) * 0.62, cs = colors();
    values.forEach((v, i) => {
      const cx = L + ((i + 0.5) * (W - L - R)) / n, vv = Math.max(0, Math.min(top, v));
      el("rect", { x: cx - bw / 2, y: Y(vv), width: bw, height: Y(0) - Y(vv), rx: 4, fill: colorsFor ? colorsFor(i, v) : cs[0] }, s);
      const t = el("text", { x: cx, y: Y(vv) - 6, "text-anchor": "middle" }, s); t.textContent = fmt(v, digits) + suffix; t.style.fill = css("--ink"); t.style.fontWeight = 600;
      const l = el("text", { x: cx, y: H - B + 18, "text-anchor": "middle" }, s); l.textContent = labels[i];
    });
    el("line", { x1: L, x2: W - R, y1: Y(0), y2: Y(0), class: "axis" }, s);
    if (yTitle) { const t = el("text", { x: 14, y: (T + H - B) / 2, "text-anchor": "middle", transform: `rotate(-90 14 ${(T + H - B) / 2})`, class: "ttl" }, s); t.textContent = yTitle; }
    target.innerHTML = ""; target.append(s);
  }
  function legend(series) {
    const cs = colors();
    return h("div", { class: "legend" }, series.map((se, i) => h("span", {}, h("i", { style: `background:${se.color || cs[i % 4]}` }), se.name)));
  }
  const range = (a, b, step = 1) => { const r = []; for (let x = a; x <= b + 1e-9; x += step) r.push(+x.toFixed(6)); return r; };

  // ---- general plot: lines, scatter points, an uncertainty band, any y range
  function plot(target, { xs, series = [], points = [], band, xTitle, yTitle, yMin, yMax, hline, vline, label, logy }) {
    const W0 = 640, H = 340, L = 60, R = 16, T = 16, B = 46, s = svg(W0, H); if (label) s.setAttribute("aria-label", label);
    const tf = (v) => (logy ? Math.log10(Math.max(v, 1e-12)) : v);
    const vals = series.flatMap((x) => x.values).concat(points.flatMap((p) => p.ys)).concat(band ? band.lo.concat(band.hi) : []).filter(isFinite).map(tf);
    let lo = yMin != null ? tf(yMin) : Math.min(...vals), hi = yMax != null ? tf(yMax) : Math.max(...vals);
    if (hline) { lo = Math.min(lo, tf(hline.y)); hi = Math.max(hi, tf(hline.y)); }
    if (hi - lo < 1e-9) { hi += 1; lo -= 1; } const pad = (hi - lo) * 0.06; if (yMin == null) lo -= pad; if (yMax == null) hi += pad;
    const allx = xs.concat(points.flatMap((p) => p.xs)), x0 = Math.min(...allx), x1 = Math.max(...allx);
    const X = (x) => L + ((x - x0) / (x1 - x0 || 1)) * (W0 - L - R), Y = (y) => T + (1 - (Math.max(lo, Math.min(hi, tf(y))) - lo) / (hi - lo)) * (H - T - B);
    const g = el("g", { class: "grid" }, s);
    for (let i = 0; i <= 4; i++) { const v = lo + ((hi - lo) * i) / 4, yy = T + (1 - i / 4) * (H - T - B); el("line", { x1: L, x2: W0 - R, y1: yy, y2: yy }, g); const t = el("text", { x: L - 8, y: yy + 4, "text-anchor": "end" }, s); t.textContent = logy ? "1e" + v.toFixed(1) : fmt(v, Math.abs(hi - lo) < 3 ? 2 : Math.abs(hi - lo) < 30 ? 1 : 0); }
    for (let i = 0; i <= 6; i++) { const v = x0 + ((x1 - x0) * i) / 6, t = el("text", { x: X(v), y: H - B + 18, "text-anchor": "middle" }, s); t.textContent = fmt(v, Math.abs(x1 - x0) < 10 ? 1 : 0); }
    if (xTitle) { const t = el("text", { x: (L + W0 - R) / 2, y: H - 6, "text-anchor": "middle", class: "ttl" }, s); t.textContent = xTitle; }
    if (yTitle) { const t = el("text", { x: 14, y: (T + H - B) / 2, "text-anchor": "middle", transform: `rotate(-90 14 ${(T + H - B) / 2})`, class: "ttl" }, s); t.textContent = yTitle; }
    const cs = colors();
    if (band) el("path", { d: xs.map((x, i) => (i ? "L" : "M") + X(x) + "," + Y(band.hi[i])).join(" ") + " " + xs.slice().reverse().map((x, j) => "L" + X(x) + "," + Y(band.lo[xs.length - 1 - j])).join(" ") + " Z", fill: band.color || cs[0], opacity: 0.18 }, s);
    if (hline) { el("line", { x1: L, x2: W0 - R, y1: Y(hline.y), y2: Y(hline.y), stroke: css("--orange"), "stroke-dasharray": "6 5", "stroke-width": 2 }, s); const t = el("text", { x: W0 - R - 4, y: Y(hline.y) - 6, "text-anchor": "end" }, s); t.textContent = hline.label; t.style.fill = css("--orange"); }
    if (vline) { el("line", { x1: X(vline.x), x2: X(vline.x), y1: T, y2: H - B, stroke: css("--muted"), "stroke-dasharray": "4 4" }, s); const t = el("text", { x: X(vline.x) + 4, y: T + 12 }, s); t.textContent = vline.label; }
    series.forEach((se, i) => { const c = se.color || cs[i % 4], sx = se.xs || xs; el("path", { d: sx.map((x, j) => (isFinite(se.values[j]) ? (j && isFinite(se.values[j - 1]) ? "L" : "M") + X(x) + "," + Y(se.values[j]) : "")).join(" "), fill: "none", stroke: c, "stroke-width": se.width || 3, "stroke-dasharray": se.dash || "", "stroke-linejoin": "round" }, s); });
    points.forEach((p) => p.xs.forEach((x, j) => el("circle", { cx: X(x), cy: Y(p.ys[j]), r: p.r || 5, fill: p.color || css("--ink"), stroke: css("--paper"), "stroke-width": 1.5 }, s)));
    target.innerHTML = "";
    const leg = series.concat(points.filter((p) => p.name).map((p) => ({ name: p.name, color: p.color || css("--ink") })));
    if (leg.length > 1) target.append(legend(leg));
    target.append(s);
  }
  const C = () => window.QML;
  const W = {};
  const note = (t) => h("p", { class: "note" }, t), explain = (t) => h("div", { class: "explain", html: t });
  const pct = (x) => fmt(100 * x, 0) + "%";
  const toggle = (label, value, onChange) => select(label, [["0", "No"], ["1", "Yes"]], value ? "1" : "0", onChange);
  const sci = (x) => (x === 0 ? "0" : Math.abs(x) >= 1e5 || Math.abs(x) < 1e-3 ? x.toExponential(1).replace("e+", "e") : fmt(x, x < 10 ? 2 : 0));

  // 1.1 how big is a quantum state?
  W.scale = (root) => {
    const chart = h("div"), out = readout([["a", "Numbers needed to describe the state"], ["g", "Memory to store them"], ["w", "Fits on"]]);
    const n = slider("Number of qubits", { min: 1, max: 60, value: 10 }, draw);
    function draw() {
      const r = C().scale({ n: n.get() });
      out.set("a", sci(r.amps)); out.set("g", r.gib < 1 ? sci(r.gib * 1024) + " MiB" : sci(r.gib) + " GiB", r.gib > 16); out.set("w", r.where, r.gib > 5e6);
      plot(chart, { xs: r.ns, series: [{ name: "log₁₀ of bytes", values: r.log10bytes }], vline: { x: n.get(), label: n.get() + " qubits" }, hline: { y: Math.log10(16 * Math.pow(2, 30)), label: "16 GiB laptop" }, xTitle: "qubits", yTitle: "log₁₀(bytes)", label: "memory versus qubits" });
    }
    layout(root, [n, explain("Describing <b>n</b> qubits exactly takes 2ⁿ complex numbers. Each extra qubit <b>doubles</b> the memory. That is why about 50 qubits is the limit for exact simulation, and why a quantum computer does not store the numbers at all: it <i>is</i> the state.")], [out, chart, note("16 bytes per complex number. Clever classical methods can go further for circuits with special structure.")]);
    draw();
  };
  // 1.2 one qubit
  W.qubit = (root) => {
    const chart = h("div"), sph = h("div"), out = readout([["p0", "Chance of reading 0"], ["p1", "Chance of reading 1"], ["z", "Average of many readings ⟨Z⟩"]]);
    const th = slider("Tilt θ (from |0⟩ towards |1⟩)", { min: 0, max: 180, value: 60, unit: "°" }, draw), ph = slider("Phase φ (turn around the axis)", { min: 0, max: 360, value: 0, unit: "°" }, draw);
    function draw() {
      const r = C().qubit({ theta: th.get(), phi: ph.get() });
      out.set("p0", pct(r.p0)); out.set("p1", pct(r.p1)); out.set("z", fmt(r.z, 2));
      const s = svg(300, 250), cx = 150, cy = 125, R = 95; el("circle", { cx, cy, r: R, fill: "none", stroke: css("--line"), "stroke-width": 2 }, s); el("ellipse", { cx, cy, rx: R, ry: R * 0.3, fill: "none", stroke: css("--line"), "stroke-dasharray": "4 4" }, s);
      const px = cx + R * (r.x * 0.95 - r.y * 0.3), py = cy - R * r.z + R * 0.3 * r.y * 0.6;
      el("line", { x1: cx, y1: cy, x2: px, y2: py, stroke: css("--c1"), "stroke-width": 4, "stroke-linecap": "round" }, s); el("circle", { cx: px, cy: py, r: 8, fill: css("--c1") }, s);
      [["|0⟩", cx, cy - R - 8], ["|1⟩", cx, cy + R + 18]].forEach(([t, x, y]) => { const e = el("text", { x, y, "text-anchor": "middle" }, s); e.textContent = t; });
      sph.innerHTML = ""; sph.append(s);
      barChart(chart, { labels: ["reads 0", "reads 1"], values: [100 * r.p0, 100 * r.p1], yMax: 100, suffix: "%", yTitle: "probability", label: "measurement probabilities" });
    }
    layout(root, [th, ph, explain("A qubit's state is an arrow on a sphere. The <b>tilt</b> sets the chance of reading 0 or 1: P(1) = sin²(θ/2). The <b>phase</b> turns the arrow around the axis. Phase does not change these chances by itself, but it decides how the qubit <i>interferes</i> later.")], [out, sph, chart]);
    draw();
  };
  // 1.3 shots
  W.shots = (root) => {
    const chart = h("div"), out = readout([["t", "True chance of 1"], ["e", "Your estimate"], ["se", "Typical error (1/√shots law)"]]);
    const th = slider("Tilt θ", { min: 0, max: 180, value: 60, unit: "°" }, draw), n = slider("Shots", { min: 10, max: 5000, step: 10, value: 100 }, draw), sd = slider("Run number (new random outcomes)", { min: 1, max: 20, value: 3 }, draw);
    function draw() {
      const r = C().shots({ theta: th.get(), shots: n.get(), seed: sd.get() });
      out.set("t", fmt(r.p1, 3)); out.set("e", fmt(r.est, 3), r.err > 2 * r.se); out.set("se", "± " + fmt(r.se, 3));
      plot(chart, { xs: r.ks, series: [{ name: "Running estimate", values: r.ests }], hline: { y: r.p1, label: "true value" }, xTitle: "shots so far", yTitle: "estimated P(1)", yMin: 0, yMax: 1, label: "estimate versus shots" });
    }
    layout(root, [th, n, sd, explain("One measurement gives a single 0 or 1 and destroys the superposition. To learn a probability you must <b>repeat</b> the circuit many times (shots). The error shrinks only as 1/√shots: ten times more accuracy costs a hundred times more shots.")], [out, chart]);
    draw();
  };
  // 1.4 interference
  W.interfere = (root) => {
    const chart = h("div"), out = readout([["p", "Chance of reading 0"], ["k", "What happened"]]);
    const ph = slider("Phase shift φ between the two paths", { min: 0, max: 360, step: 5, value: 0, unit: "°" }, draw), pk = toggle("Peek at the path in the middle?", false, draw);
    function draw() {
      const r = C().interfere({ phi: ph.get(), peek: pk.get() === "1" });
      out.set("p", pct(r.p0)); out.set("k", pk.get() === "1" ? "no interference: 50/50" : r.p0 > 0.95 ? "paths add up" : r.p0 < 0.05 ? "paths cancel" : "partial interference");
      plot(chart, { xs: r.phs, series: [{ name: "P(read 0)", values: r.p0s }], vline: { x: ph.get(), label: "φ" }, xTitle: "phase shift φ (degrees)", yTitle: "probability", yMin: 0, yMax: 1, label: "interference fringe" });
    }
    layout(root, [ph, pk, explain("Circuit: <b>H → phase φ → H</b>. The first H splits the qubit into two paths, the phase delays one, the second H recombines them. Amplitudes <b>add or cancel</b>: P(0) = cos²(φ/2). Quantum algorithms are choreographed interference: wrong answers cancel, right answers add.")], [out, chart]);
    draw();
  };
  // 1.5 entanglement
  W.bell = (root) => {
    const chart = h("div"), out = readout([["s", "CHSH score S"], ["v", "Verdict"]]);
    const b = slider("Bob's measurement angle", { min: 0, max: 90, value: 20, unit: "°" }, draw), en = toggle("Entangle the two qubits (H + CNOT)?", true, draw);
    function draw() {
      const r = C().bell({ b: b.get(), entangled: en.get() === "1" });
      out.set("s", fmt(r.S, 2), r.S > 2); out.set("v", r.S > 2.0001 ? "beats every classical explanation (S > 2)" : "explainable classically (S ≤ 2)");
      plot(chart, { xs: r.bs, series: [{ name: "CHSH score", values: r.Ss }], hline: { y: 2, label: "classical limit 2" }, vline: { x: b.get(), label: "angle" }, xTitle: "Bob's angle (degrees)", yTitle: "S", yMin: 0, yMax: 3, label: "CHSH score" });
    }
    layout(root, [b, en, explain("Alice and Bob each measure one qubit of a pair, choosing between two angles. Any explanation with pre-agreed answers gives a score <b>S ≤ 2</b>. An entangled pair reaches <b>2√2 ≈ 2.83</b>. Entanglement is correlation stronger than any shared instruction sheet allows.")], [out, chart, note("Alice uses 0° and 90°; Bob uses ±his angle. Exact simulation of the Bell state (|00⟩ + |11⟩)/√2.")]);
    draw();
  };
  // 1.6 a circuit that learns
  W.train1 = (root) => {
    const chart = h("div"), out = readout([["l", "Final loss"], ["o", "Model output ⟨Z⟩"], ["v", "Verdict"]]);
    const lr = slider("Learning rate", { min: 0.02, max: 2.5, step: 0.02, value: 0.3, digits: 2 }, draw), st = slider("Training steps", { min: 5, max: 60, value: 30 }, draw), tg = slider("Target output", { min: -0.9, max: 0.9, step: 0.1, value: -0.5, digits: 1 }, draw);
    function draw() {
      const r = C().train1({ lr: lr.get(), steps: st.get(), target: tg.get() });
      out.set("l", fmt(r.loss, 4), r.loss > 0.01); out.set("o", fmt(r.out, 2)); out.set("v", r.loss < 0.001 ? "learned" : lr.get() > 1.8 ? "overshooting" : "not there yet");
      plot(chart, { xs: r.its, series: [{ name: "Loss", values: r.Ls }], xTitle: "training step", yTitle: "loss", yMin: 0, label: "training curve" });
    }
    layout(root, [lr, st, tg, explain("The smallest quantum model: one qubit, one rotation <b>RY(θ)</b>, output ⟨Z⟩ = cos θ. Training turns the knob θ downhill on the loss (output − target)². The slope comes from the circuit itself, by running it at θ ± 90° (the <b>parameter-shift rule</b>).")], [out, chart]);
    draw();
  };
  // 1.7 the hybrid loop with shots
  W.hybridloop = (root) => {
    const chart = h("div"), out = readout([["l", "Final loss"], ["r", "Circuit runs used"], ["v", "Verdict"]]);
    const sh = slider("Shots per circuit", { min: 5, max: 2000, step: 5, value: 20 }, draw), st = slider("Training steps", { min: 5, max: 60, value: 30 }, draw), sd = slider("Run number", { min: 1, max: 20, value: 5 }, draw);
    function draw() {
      const r = C().train1({ lr: 0.3, steps: st.get(), shots: sh.get(), seed: sd.get() });
      out.set("l", fmt(r.loss, 4), r.loss > 0.01); out.set("r", fmt(r.runs)); out.set("v", r.loss < 0.002 ? "good enough" : "too noisy: more shots or steps");
      plot(chart, { xs: r.its, series: [{ name: "Loss", values: r.Ls }], xTitle: "training step", yTitle: "loss", yMin: 0, label: "noisy training curve" });
    }
    layout(root, [sh, st, sd, explain("In a <b>hybrid loop</b> the quantum processor only estimates numbers from repeated shots; a classical optimiser decides the next parameters. Few shots make the slope noisy and training wobbles. Every step costs 3 circuits × shots, so accuracy is paid for in <b>circuit runs</b>.")], [out, chart]);
    draw();
  };
  // 1.8 noise and depth
  W.noisedepth = (root) => {
    const chart = h("div"), out = readout([["g", "Two-qubit gates"], ["f", "Chance the whole circuit ran without error"], ["m", "Depth where it drops to 10%"]]);
    const n = slider("Qubits", { min: 2, max: 150, value: 20 }, draw), d = slider("Circuit depth (layers)", { min: 1, max: 200, value: 20 }, draw), p = slider("Error per two-qubit gate", { min: 0.01, max: 2, step: 0.01, value: 0.5, unit: "%", digits: 2 }, draw);
    function draw() {
      const r = C().frontier({ n: n.get(), depth: d.get(), p: p.get() });
      out.set("g", fmt(r.gates)); out.set("f", pct(r.fid), r.fid < 0.1); out.set("m", fmt(r.maxDepth) + " layers");
      plot(chart, { xs: r.ds, series: [{ name: "Chance of an error-free run", values: r.fids }], vline: { x: d.get(), label: "your depth" }, hline: { y: 0.1, label: "10%" }, xTitle: "depth (layers)", yTitle: "probability", yMin: 0, yMax: 1, label: "fidelity versus depth" });
    }
    layout(root, [n, d, p, explain("Every gate fails with a small chance. The chance that <b>nothing</b> went wrong is (1 − p) raised to the number of gates, so it falls <b>exponentially</b> with circuit size. Today's machines are NISQ: noisy, intermediate-scale. Useful circuits must be shallow, or errors must be corrected.")], [out, chart, note("A simple model: independent errors, one two-qubit gate per pair per layer.")]);
    draw();
  };
  // 2.1 two-qubit circuit playground
  W.circuit = (root) => {
    const chart = h("div"), out = readout([["b", "Bell-state score"], ["a", "Amplitudes (00, 01, 10, 11)"]]);
    const opts = [["I", "(nothing)"], ["H0", "H on qubit 0"], ["H1", "H on qubit 1"], ["X0", "X on qubit 0"], ["X1", "X on qubit 1"], ["Z0", "Z on qubit 0"], ["RY0", "RY(θ) on qubit 0"], ["RY1", "RY(θ) on qubit 1"], ["CX01", "CNOT 0 → 1"], ["CX10", "CNOT 1 → 0"], ["CZ", "CZ"]];
    const g = [select("Gate 1", opts, "H0", draw), select("Gate 2", opts, "I", draw), select("Gate 3", opts, "I", draw), select("Gate 4", opts, "I", draw)], th = slider("θ for RY gates", { min: 0, max: 180, value: 90, unit: "°" }, draw);
    function draw() {
      const r = C().circuit({ ops: g.map((x) => x.get()), theta: th.get() });
      out.set("b", fmt(r.bell, 2), r.bell > 0.99); out.set("a", r.amps.map((x) => fmt(x, 2)).join(", "));
      barChart(chart, { labels: r.labels.map((l) => "|" + l + "⟩"), values: r.p.map((x) => 100 * x), yMax: 100, suffix: "%", yTitle: "probability", label: "outcome probabilities" });
    }
    layout(root, [...g, th, explain("Build a circuit from up to four gates and watch the four outcome probabilities. This is exactly what the statevector simulator you write in this module does: a list of 4 numbers, updated gate by gate. Labels read <b>|qubit 1, qubit 0⟩</b>.")], [out, chart]);
    draw();
  };
  // 2.2 encoding and Fourier
  W.fourier = (root) => {
    const chart = h("div"), out = readout([["e", "Fit error"], ["f", "Highest frequency the model can express"]]);
    const L = slider("Times the data is encoded (layers L)", { min: 1, max: 12, value: 1 }, draw), tg = select("Target function", [["two", "sin x + sin 3x mix"], ["smooth", "smooth cosine"], ["step", "square wave"]], "two", draw);
    function draw() {
      const r = C().fourier({ L: L.get(), target: tg.get() });
      out.set("e", fmt(r.err, 3), r.err > 0.05); out.set("f", String(r.freqs));
      plot(chart, { xs: r.xs, series: [{ name: "Target", values: r.truth, color: css("--muted"), dash: "6 5" }, { name: "Best quantum model with L encodings", values: r.pred }], xTitle: "input x", yTitle: "output", yMin: -1.2, yMax: 1.2, label: "Fourier fit" });
    }
    layout(root, [L, tg, explain("A circuit that encodes x with rotations computes a <b>Fourier series</b> in x. Encoding x once gives only frequency 1; repeating the encoding L times (data re-uploading) unlocks frequencies up to L. The encoding, not the trainable gates, decides <b>which functions</b> the model can ever express.")], [out, chart, note("Shown: the best possible fit with frequencies 0…L, following Schuld, Sweke and Meyer (2021).")]);
    draw();
  };
  // 2.3 variational classifier
  W.vqc = (root) => {
    const chart = h("div"), map = h("div"), out = readout([["tr", "Training accuracy"], ["te", "Test accuracy"], ["p", "Trainable parameters"], ["ev", "Circuit evaluations"]]);
    const L = slider("Layers", { min: 1, max: 4, value: 1 }, draw), ep = slider("Epochs", { min: 5, max: 60, step: 5, value: 20 }, draw);
    function draw() {
      const r = C().vqc({ layers: L.get(), epochs: ep.get() });
      out.set("tr", pct(r.accTrain)); out.set("te", pct(r.accTest), r.accTest < 0.9); out.set("p", String(r.params)); out.set("ev", fmt(r.evals));
      const s = svg(300, 300), X = (v) => 150 + v * 95, Y = (v) => 150 - v * 95;
      r.grid.forEach(([a, b, o]) => el("rect", { x: X(a) - 7.2, y: Y(b) - 7.2, width: 14.4, height: 14.4, fill: o > 0 ? css("--c1") : css("--c2"), opacity: 0.12 + 0.3 * Math.min(1, Math.abs(o)) }, s));
      r.train.X.forEach((x, i) => el("circle", { cx: X(x[0]), cy: Y(x[1]), r: 5, fill: r.train.y[i] > 0 ? css("--c1") : css("--c2"), stroke: css("--paper"), "stroke-width": 1.5 }, s));
      map.innerHTML = ""; map.append(s);
      plot(chart, { xs: r.ep, series: [{ name: "Training loss", values: r.Ls }], xTitle: "epoch", yTitle: "loss", yMin: 0, label: "training loss" });
    }
    layout(root, [L, ep, explain("A real two-qubit classifier, simulated exactly in your browser: encode the point with rotations, apply trainable rotations and a CNOT, read ⟨Z⟩, and train with parameter-shift gradients and Adam. Task: is the point <b>inside the circle</b>? One layer cannot bend the boundary enough; two can.")], [out, map, chart, note("Dots: training points. Shading: the model's answer across the plane. 40 training and 60 test points, synthetic.")]);
    draw();
  };
  // 2.4 gradients
  W.pshift = (root) => {
    const chart = h("div"), out = readout([["ps", "Parameter-shift error"], ["fd", "Finite-difference error"], ["r", "Finite difference is worse by"]]);
    const sh = slider("Shots per circuit", { min: 20, max: 5000, step: 20, value: 200 }, draw), ep = slider("Finite-difference step ε", { min: 0.01, max: 1.5, step: 0.01, value: 0.1, digits: 2 }, draw), th = slider("Parameter value θ", { min: 0, max: 180, value: 60, unit: "°" }, draw);
    function draw() {
      const r = C().pshift({ shots: sh.get(), eps: ep.get(), theta: th.get() });
      out.set("ps", fmt(r.errPS, 3)); out.set("fd", fmt(r.errFD, 3), r.ratio > 2); out.set("r", "× " + fmt(r.ratio, 1));
      plot(chart, { xs: r.es, series: [{ name: "Finite difference", values: r.fds }, { name: "Parameter shift", values: r.pss }], vline: { x: ep.get(), label: "ε" }, xTitle: "step ε (radians)", yTitle: "gradient error", yMin: 0, yMax: 0.6, label: "gradient error" });
    }
    layout(root, [sh, ep, th, explain("On hardware every number is noisy. A finite difference divides that noise by a tiny ε and <b>amplifies</b> it; a large ε is biased. The <b>parameter-shift rule</b> uses a big shift of 90° and is still exact for rotation gates, so its error is just shot noise.")], [out, chart]);
    draw();
  };
  // 2.5 quantum kernels
  W.qkernel = (root) => {
    const chart = h("div"), out = readout([["m", "Typical kernel value between two points"], ["s", "Shots to measure it to 10%"], ["v", "Verdict"]]);
    const n = slider("Qubits (= features)", { min: 1, max: 20, value: 4 }, draw), sc = slider("Encoding scale", { min: 0.1, max: 1.5, step: 0.05, value: 1, digits: 2 }, draw);
    function draw() {
      const r = C().qkernel({ n: n.get(), scale: sc.get() });
      out.set("m", sci(r.mean), r.mean < 0.01); out.set("s", sci(r.shots)); out.set("v", r.mean < 0.01 ? "concentrated: every point looks different from every other" : "informative");
      plot(chart, { xs: r.ns, series: [{ name: "Average kernel value", values: r.means }], vline: { x: n.get(), label: "n" }, xTitle: "qubits", yTitle: "kernel value", logy: true, label: "kernel concentration" });
    }
    layout(root, [n, sc, explain("A quantum kernel is the <b>overlap</b> of two encoded states: similar inputs → value near 1. With many qubits and a wide encoding, almost all pairs have overlap near <b>zero</b> (exponential concentration), and telling tiny values apart needs astronomically many shots. Shrinking the encoding scale restores usable values.")], [out, chart, note("Product feature map, 24 random points; the line is the exact average for this map.")]);
    draw();
  };
  // 2.6 VQE
  W.vqe = (root) => {
    const chart = h("div"), out = readout([["e", "Energy of your state"], ["g", "Above the true ground state"], ["c", "Chemical accuracy (1.6 mHa)?"]]);
    const th = slider("Circuit parameter θ", { min: -180, max: 180, value: 0, unit: "°" }, draw), sh = slider("Shots per term (0 = exact)", { min: 0, max: 20000, step: 100, value: 0 }, draw);
    function draw() {
      const r = C().vqe({ theta: th.get(), shots: sh.get() });
      out.set("e", fmt(r.E, 4) + " Ha"); out.set("g", fmt(r.err, 1) + " mHa", Math.abs(r.err) > 1.6); out.set("c", Math.abs(r.err) <= 1.6 ? "yes" : "not yet");
      plot(chart, { xs: r.ts, series: [{ name: "Energy E(θ)", values: r.Es }], vline: { x: th.get(), label: "θ" }, hline: { y: r.Emin, label: "ground state" }, xTitle: "θ (degrees)", yTitle: "energy (hartree)", label: "VQE energy landscape" });
    }
    layout(root, [th, sh, explain("<b>VQE</b>: prepare a trial state with a parameterised circuit, measure its energy term by term, and let a classical optimiser lower it. The variational principle guarantees the measured energy is never below the true ground state. Here: a two-qubit model of the hydrogen molecule; θ = 0 is the Hartree–Fock starting point.")], [out, chart, note("Two-qubit reduced H₂ Hamiltonian near the equilibrium bond length; electronic energy only. Teaching precision.")]);
    draw();
  };
  // 2.7 QAOA
  W.qaoa = (root) => {
    const chart = h("div"), out = readout([["r", "Expected cut ÷ best cut"], ["p", "Chance of reading a best cut"], ["b", "Random guessing gives"]]);
    const g = select("Graph", [["ring4", "Ring of 4 nodes"], ["house", "House: 5 nodes, 6 edges"], ["tri", "Triangle"]], "ring4", draw), ga = slider("Cost angle γ", { min: 0, max: 3.14, step: 0.02, value: 0.3, digits: 2 }, draw), be = slider("Mixer angle β", { min: 0, max: 1.57, step: 0.01, value: 0.2, digits: 2 }, draw);
    function draw() {
      const r = C().qaoa({ gamma: ga.get(), beta: be.get(), graph: g.get() });
      out.set("r", fmt(r.ratio, 3), r.ratio < r.random + 0.02); out.set("p", pct(r.pOpt)); out.set("b", fmt(r.random, 3));
      barChart(chart, { labels: r.labels, values: r.dist.map((x) => 100 * x), yMax: 100, suffix: "%", yTitle: "probability", label: "distribution of cut sizes" });
    }
    layout(root, [g, ga, be, explain("<b>MaxCut</b>: split the nodes into two groups to cut as many edges as possible. QAOA alternates a <b>cost</b> step (phase each split by its cut size, angle γ) and a <b>mixer</b> step (rotate all qubits, angle β). A classical optimiser tunes γ and β so that good cuts interfere constructively.")], [out, chart, note("One QAOA layer (p = 1), exact simulation.")]);
    draw();
  };
  // 2.8 barren plateaus
  W.plateau = (root) => {
    const chart = h("div"), out = readout([["v", "Gradient variance at your size"], ["s", "Shots to see one gradient"], ["k", "Verdict"]]);
    const n = slider("Qubits", { min: 2, max: 10, value: 6 }, draw), cost = select("What the loss measures", [["g", "All qubits at once (global)"], ["l", "One qubit (local)"]], "g", draw), dp = select("Circuit depth", [["0", "Deep: layers = qubits"], ["2", "Shallow: 2 layers"]], "0", draw);
    function draw() {
      const r = C().plateau({ n: n.get(), layers: +dp.get(), global: cost.get() === "g" });
      out.set("v", sci(r.v), r.v < 0.01); out.set("s", sci(r.shots)); out.set("k", r.log10vars[8] - r.log10vars[0] < -1.5 ? "barren plateau: gradients vanish exponentially" : "trainable at these sizes");
      plot(chart, { xs: r.ns, series: [{ name: "Variance of the gradient", values: r.vars }], vline: { x: n.get(), label: "n" }, xTitle: "qubits", yTitle: "variance", logy: true, label: "gradient variance" });
    }
    layout(root, [n, cost, dp, explain("Start a deep, random circuit and the loss landscape is almost perfectly <b>flat</b>: the gradient's variance shrinks exponentially with qubits, so finding the downhill direction needs exponentially many shots. Local losses and shallow circuits avoid the plateau, but such circuits are often easy to simulate classically. That tension is the central open problem.")], [out, chart, note("Random hardware-efficient circuits (RY, RZ, CZ), 60 to 120 random starts per point, exact simulation.")]);
    draw();
  };
  // 3.1 the useful frontier
  W.frontier = (root) => {
    const chart = h("div"), out = readout([["z", "Where this circuit sits"], ["f", "Error-free run probability"], ["o", "Extra shots for error mitigation"]]);
    const n = slider("Qubits", { min: 5, max: 200, value: 30 }, draw), d = slider("Depth (layers)", { min: 1, max: 200, value: 20 }, draw), p = slider("Two-qubit gate error", { min: 0.01, max: 1, step: 0.01, value: 0.3, unit: "%", digits: 2 }, draw);
    function draw() {
      const r = C().frontier({ n: n.get(), depth: d.get(), p: p.get() });
      out.set("z", r.zone, r.fid < 0.01 || r.simulable); out.set("f", r.fid < 0.001 ? sci(r.fid) : pct(r.fid)); out.set("o", "× " + sci(r.overhead));
      plot(chart, { xs: r.ds, series: [{ name: "Error-free probability", values: r.fids }], vline: { x: d.get(), label: "depth" }, hline: { y: 0.01, label: "noise floor" }, xTitle: "depth", yTitle: "probability", logy: true, yMin: 1e-6, yMax: 1, label: "frontier" });
    }
    layout(root, [n, d, p, explain("A useful near-term experiment must sit in a narrow window: <b>too small</b> and a laptop simulates it; <b>too deep</b> and noise erases the answer. Error mitigation widens the window but its shot cost grows roughly as 1/fidelity². Error correction removes the ceiling at the price of many physical qubits per logical qubit.")], [out, chart, note("Rules of thumb: exact simulation up to about 50 qubits; structured circuits can be simulated far beyond that.")]);
    draw();
  };
  // 3.2 classical surrogate
  W.surrogate = (root) => {
    const chart = h("div"), out = readout([["e", "Surrogate error"], ["c", "Quantum circuit calls used"], ["v", "Verdict"]]);
    const K = slider("Frequencies in the classical surrogate", { min: 1, max: 8, value: 2 }, draw), m = slider("Points sampled from the quantum model", { min: 4, max: 60, value: 30 }, draw), sh = slider("Shots per point (0 = exact)", { min: 0, max: 2000, step: 50, value: 0 }, draw);
    function draw() {
      const r = C().surrogate({ K: K.get(), m: m.get(), shots: sh.get() });
      out.set("e", fmt(r.err, 3), r.err > 0.05); out.set("c", String(r.calls)); out.set("v", r.err < 0.02 ? "the quantum model can be replaced by a classical one" : "not captured yet");
      plot(chart, { xs: r.xs, series: [{ name: "Trained quantum model", values: r.qm, color: css("--muted"), dash: "6 5" }, { name: "Classical surrogate", values: r.pred }], points: [{ xs: r.pts[0], ys: r.pts[1], name: "Sampled outputs", r: 3.5 }], xTitle: "input x", yTitle: "output", label: "classical surrogate" });
    }
    layout(root, [K, m, sh, explain("The trained quantum model here has 4 frequencies. Sample its outputs, fit a classical Fourier model, and once the surrogate has <b>enough frequencies</b> it reproduces the quantum model exactly. After that the quantum computer is no longer needed for predictions. A real advantage must survive this test.")], [out, chart, note("After Schreiber, Eisert and Meyer (2023) and Landman et al. (2022). One-dimensional toy.")]);
    draw();
  };
  // 3.3 QUBO
  W.qubo = (root) => {
    const chart = h("div"), out = readout([["f", "Lowest-energy answer is"], ["c", "Its travel cost"], ["o", "Best valid cost"], ["v", "Binary variables"]]);
    const A = slider("Penalty weight A", { min: 0, max: 12, step: 0.25, value: 1, digits: 2 }, draw);
    function draw() {
      const r = C().qubo({ A: A.get() });
      out.set("f", r.feasible ? "a valid assignment" : "invalid: " + r.violations + " rule violations", !r.feasible); out.set("c", String(r.cost)); out.set("o", String(r.opt)); out.set("v", "9 (3 × 3)");
      plot(chart, { xs: r.As, series: [{ name: "Is the lowest-energy answer valid? (1 = yes)", values: r.feas }], vline: { x: A.get(), label: "A" }, xTitle: "penalty weight A", yTitle: "valid", yMin: 0, yMax: 1.2, label: "feasibility versus penalty" });
    }
    layout(root, [A, explain("Assign 3 electric buses to 3 chargers, one each, at least total cost. As a <b>QUBO</b> every (bus, charger) pair is one binary variable, and the rules become <b>penalties</b>: energy = cost + A × violations. Too small an A and the cheapest answer breaks the rules; A must exceed the saving from cheating. N buses need N² qubits.")], [out, chart, note("All 512 bit strings are checked exactly. Costs are illustrative.")]);
    draw();
  };
  // 3.4 quantum reservoir
  W.reservoir = (root) => {
    const chart = h("div"), out = readout([["q", "Quantum reservoir error"], ["l", "Linear model error"], ["p", "\"Same as now\" forecast error"], ["v", "Verdict"]]);
    const nq = slider("Reservoir qubits", { min: 2, max: 6, value: 4 }, draw), w = slider("Past steps fed in", { min: 2, max: 6, value: 3 }, draw), nz = slider("Sensor noise", { min: 0, max: 0.15, step: 0.01, value: 0.05, digits: 2 }, draw);
    function draw() {
      const r = C().reservoir({ nq: nq.get(), w: w.get(), noise: nz.get() });
      out.set("q", fmt(r.errQ, 3)); out.set("l", fmt(r.errLin, 3)); out.set("p", fmt(r.errPersist, 3)); out.set("v", r.ratio < 0.95 ? "reservoir ahead of the linear baseline" : r.ratio > 1.05 ? "linear baseline wins" : "a tie");
      plot(chart, { xs: r.ts, series: [{ name: "Measured flow", values: r.truth, color: css("--muted"), dash: "6 5" }, { name: "Quantum reservoir", values: r.q }, { name: "Linear model", values: r.linear }], xTitle: "hour", yTitle: "normalised flow", yMin: 0, yMax: 1.1, label: "one-step forecast" });
    }
    layout(root, [nq, w, nz, explain("A <b>quantum reservoir</b> is a fixed, untrained circuit: feed in recent traffic counts, read out a few averages, and train only a classical linear layer on top. No gradients, no barren plateaus. The honest question is the last column: does it beat a <b>simple classical baseline</b> on the same inputs?")], [out, chart, note("Synthetic daily flow pattern with noise; 140 hours for training, the rest for testing.")]);
    draw();
  };
  // 3.5 chemistry scale
  W.chem = (root) => {
    const chart = h("div"), out = readout([["q", "Logical qubits needed"], ["d", "Size of the exact classical problem"], ["c", "Verdict"]]);
    const M = slider("Active orbitals", { min: 2, max: 80, value: 10 }, draw);
    function draw() {
      const r = C().chem({ orbitals: M.get() });
      out.set("q", String(r.qubits)); out.set("d", "10^" + fmt(r.log10dim, 1) + " configurations", r.log10dim > 12); out.set("c", r.classical);
      plot(chart, { xs: r.ms, series: [{ name: "log₁₀ of configurations", values: r.dims }], vline: { x: M.get(), label: "orbitals" }, hline: { y: 12, label: "about the exact classical limit" }, xTitle: "active orbitals", yTitle: "log₁₀(size)", label: "chemistry scale" });
    }
    layout(root, [M, explain("Simulating electrons is the task quantum computers were first proposed for. With M orbitals the quantum computer needs about <b>2M qubits</b>, while the exact classical problem grows like a binomial coefficient squared. Battery cathodes, catalysts for green ammonia and CO₂ capture need 50 to 150 orbitals: far past exact classical methods, and squarely a job for error-corrected machines.")], [out, chart, note("Half-filled active space, Jordan–Wigner encoding. Classical approximations (DMRG, coupled cluster) reach further than the exact limit.")]);
    draw();
  };
  // 3.6 Born machine
  W.qcbm = (root) => {
    const chart = h("div"), out = readout([["k", "Mismatch (KL divergence)"], ["p", "Trainable parameters"]]);
    const L = slider("Layers", { min: 1, max: 4, value: 1 }, draw), ep = slider("Training epochs", { min: 0, max: 120, step: 10, value: 60 }, draw);
    function draw() {
      const r = C().qcbm({ layers: L.get(), epochs: ep.get() });
      out.set("k", fmt(r.kl, 3), r.kl > 0.05); out.set("p", String(r.params));
      const s = svg(640, 300), W0 = 640, H = 300, top = 0.35, Y = (v) => 24 + (1 - v / top) * 236; el("line", { x1: 50, x2: W0 - 10, y1: Y(0), y2: Y(0), class: "axis" }, s);
      r.tgt.forEach((t, i) => { const x = 60 + i * 71; el("rect", { x, y: Y(t), width: 26, height: Y(0) - Y(t), rx: 3, fill: css("--muted"), opacity: 0.55 }, s); el("rect", { x: x + 28, y: Y(Math.min(top, r.p[i])), width: 26, height: Y(0) - Y(Math.min(top, r.p[i])), rx: 3, fill: css("--c1") }, s); const l = el("text", { x: x + 27, y: H - 16, "text-anchor": "middle" }, s); l.textContent = r.labels[i]; });
      chart.innerHTML = ""; chart.append(legend([{ name: "Target distribution", color: css("--muted") }, { name: "Born machine", color: css("--c1") }]), s);
    }
    layout(root, [L, ep, explain("A <b>Born machine</b> is a generative model: measure the circuit and each bit string appears with probability |amplitude|². Training reshapes the circuit until its samples follow a target distribution, here 8 demand scenarios. Sampling is where the strongest theoretical quantum advantages are known.")], [out, chart, note("Three qubits, exact probabilities. Target: an illustrative two-peaked distribution.")]);
    draw();
  };
  // 3.7 error correction
  W.qec = (root) => {
    const chart = h("div"), out = readout([["l", "Logical error per step"], ["q", "Physical qubits per logical qubit"], ["t", "Total physical qubits"]]);
    const p = slider("Physical error rate", { min: 0.01, max: 1.5, step: 0.01, value: 0.1, unit: "%", digits: 2 }, draw), d = slider("Code distance d", { min: 3, max: 27, step: 2, value: 11 }, draw), lq = slider("Logical qubits wanted", { min: 1, max: 2000, value: 100 }, draw);
    function draw() {
      const r = C().qec({ p: p.get(), d: d.get(), logical: lq.get() });
      out.set("l", sci(r.pL), !r.below); out.set("q", fmt(r.perLogical)); out.set("t", fmt(r.physical));
      plot(chart, { xs: r.ds, series: [{ name: "Logical error rate", values: r.ds.map((_, i) => Math.pow(10, r.log10s[i])) }], vline: { x: d.get(), label: "d" }, xTitle: "code distance", yTitle: "logical error", logy: true, label: "logical error versus distance" });
    }
    layout(root, [p, d, lq, explain("<b>Error correction</b> spreads one logical qubit over many physical ones and keeps checking for errors. Below a threshold error rate (about 1% for the surface code), every increase in the code distance <b>suppresses</b> logical errors exponentially. Above it, adding qubits makes things worse.")], [out, chart, note("Rule of thumb for the surface code: p_L ≈ 0.1 (p / 1%)^((d+1)/2), about 2d² physical qubits per logical qubit. Newer codes need fewer.")]);
    draw();
  };
  // 3.8 shot budget
  W.budget = (root) => {
    const chart = h("div"), out = readout([["c", "Circuits to run"], ["s", "Total shots"], ["h", "Machine time"]]);
    const P = slider("Trainable parameters", { min: 2, max: 200, value: 20 }, draw), sh = slider("Shots per circuit", { min: 100, max: 10000, step: 100, value: 1000 }, draw), it = slider("Training iterations", { min: 10, max: 500, step: 10, value: 100 }, draw), b = slider("Data points per iteration", { min: 1, max: 100, value: 20 }, draw), ms = select("Hardware speed", [["1", "about 1 ms per shot (superconducting)"], ["200", "about 200 ms per shot (trapped ions, atoms)"]], "1", draw);
    function draw() {
      const r = C().budget({ params: P.get(), shots: sh.get(), iters: it.get(), batch: b.get(), ms: +ms.get() });
      out.set("c", sci(r.circuits)); out.set("s", sci(r.total)); out.set("h", r.hours < 1 ? fmt(r.hours * 60) + " min" : r.hours < 48 ? fmt(r.hours, 1) + " h" : fmt(r.hours / 24, 1) + " days", r.hours > 24);
      plot(chart, { xs: r.ps, series: [{ name: "Machine time (hours)", values: r.hrs }], vline: { x: P.get(), label: "parameters" }, xTitle: "trainable parameters", yTitle: "hours", yMin: 0, label: "time versus parameters" });
    }
    layout(root, [P, sh, it, b, ms, explain("Before you write a proposal, count the shots. Parameter-shift training needs <b>2 circuits per parameter per data point per iteration</b>, each repeated for shots. Classical backpropagation costs about one extra pass regardless of the number of parameters; quantum training has no such shortcut yet.")], [out, chart, note("Order-of-magnitude speeds; queueing, compilation and calibration time are extra.")]);
    draw();
  };

  window.IAMWidgets = W;
  window.IAMChart = { lineChart, barChart, plot };
})();
