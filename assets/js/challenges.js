/* Simulation challenges: predict, then steer a small model to a goal, with animated feedback.
   Also adds progress bars, animations and a celebration to every multiple-choice quiz on the page.
   Challenge data: window.CHALLENGES[module] = [{title, level, icon, model, fixed, controls[], metric, op, target, tol, view, gmin, gmax, unit,
   goal, predict:{q, options[], answer}, hint, explain, solution}]. All numbers are teaching toys. */
(function () {
  "use strict";
  const NS = "http://www.w3.org/2000/svg";
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const css = (v) => getComputedStyle(document.documentElement).getPropertyValue(v).trim();
  const fmt = (x, d = 0) => (isFinite(x) ? Number(x).toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d }) : "–");
  const reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  const h = (tag, attrs = {}, ...kids) => { const e = document.createElement(tag); for (const [k, v] of Object.entries(attrs)) { if (k === "class") e.className = v; else if (k === "html") e.innerHTML = v; else if (k.startsWith("on")) e.addEventListener(k.slice(2), v); else e.setAttribute(k, v); } kids.flat().forEach((c) => c != null && e.append(c.nodeType ? c : document.createTextNode(c))); return e; };
  const sv = (t, a, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); if (p) p.append(e); return e; };
  const icon = (name) => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${(window.GCAM_ICONS || {})[name] || ""}"/></svg>`;
  const range = (a, b, s = 1) => { const r = []; for (let x = a; x <= b + 1e-9; x += s) r.push(+x.toFixed(6)); return r; };
  const logit = (costs, lam) => { const w = costs.map((c) => Math.pow(Math.max(c, 1e-6), lam)); const s = w.reduce((a, b) => a + b, 0); return w.map((x) => x / s); };

  // ------------------------------------------------------------------ toy models: (params) -> {value, line?, bars?}; all call the shared cores in core.js
  const SC = () => window.QML;
  const ln = (xs, series, extra) => Object.assign({ xs, series }, extra || {});
  const M = {
    scale(p) { const r = SC().scale(p); return { value: { gib: r.gib, log2gib: Math.log2(r.gib) }, line: ln(r.ns, [{ name: "log₁₀ bytes", values: r.log10bytes }], { yTitle: "log₁₀(bytes)", xTitle: "qubits" }) }; },
    qubit(p) { const r = SC().qubit(p); return { value: { p1: 100 * r.p1, x: r.x, z: r.z }, bars: { labels: ["reads 0", "reads 1"], values: [100 * r.p0, 100 * r.p1], yMax: 100, yTitle: "%" } }; },
    shots(p) { const r = SC().shots(p); return { value: { se: r.se, shots: p.shots }, line: ln(r.ks, [{ name: "Estimate", values: r.ests }], { yTitle: "P(1)", xTitle: "shots", yMax: 1 }) }; },
    interfere(p) { const r = SC().interfere({ phi: p.phi, peek: !!p.peek }); return { value: { p0: 100 * r.p0 }, line: ln(r.phs, [{ name: "P(0)", values: r.p0s }], { yTitle: "probability", xTitle: "phase (°)", yMax: 1 }) }; },
    bell(p) { const r = SC().bell({ b: p.b, entangled: p.entangled !== false }); return { value: { S: r.S }, line: ln(r.bs, [{ name: "S", values: r.Ss }], { yTitle: "S", xTitle: "angle (°)", yMax: 3, hline: { y: 2, label: "classical limit" } }) }; },
    train1(p) { const r = SC().train1(p); return { value: { loss: r.loss, runs: r.runs }, line: ln(r.its, [{ name: "Loss", values: r.Ls }], { yTitle: "loss", xTitle: "step" }) }; },
    frontier(p) { const r = SC().frontier(p); return { value: { fid: 100 * r.fid, gates: r.gates, maxDepth: r.maxDepth }, line: ln(r.ds, [{ name: "Error-free probability", values: r.fids }], { yTitle: "probability", xTitle: "depth", yMax: 1 }) }; },
    circuit(p) { const r = SC().circuit({ ops: [["I", "H0", "X0", "RY0"][p.g1 || 0], ["I", "H1", "X1", "CX01"][p.g2 || 0], ["I", "CX01", "CZ", "X1"][p.g3 || 0]], theta: p.theta || 90 }); return { value: { bell: r.bell, p11: 100 * r.p[3], p01: 100 * r.p[1] }, bars: { labels: r.labels, values: r.p.map((x) => 100 * x), yMax: 100, yTitle: "%" } }; },
    fourier(p) { const r = SC().fourier(p); return { value: { err: r.err }, line: ln(r.xs, [{ name: "Target", values: r.truth }, { name: "Model", values: r.pred }], { yTitle: "output", xTitle: "x", yMin: -1.2, yMax: 1.2 }) }; },
    vqc(p) { const r = SC().vqc(p); return { value: { acc: 100 * r.accTest, evals: r.evals }, line: ln(r.ep, [{ name: "Loss", values: r.Ls }], { yTitle: "loss", xTitle: "epoch" }) }; },
    pshift(p) { const r = SC().pshift(p); return { value: { errFD: r.errFD, errPS: r.errPS, ratio: r.ratio }, line: ln(r.es, [{ name: "Finite difference", values: r.fds }, { name: "Parameter shift", values: r.pss }], { yTitle: "error", xTitle: "ε", yMax: 0.6 }) }; },
    qkernel(p) { const r = SC().qkernel(p); return { value: { mean: r.mean, log10shots: Math.log10(r.shots) }, line: ln(r.ns, [{ name: "log₁₀ kernel", values: r.means.map(Math.log10) }], { yTitle: "log₁₀(kernel)", xTitle: "qubits", yMin: -8, yMax: 0 }) }; },
    vqe(p) { const r = SC().vqe(p); return { value: { err: Math.abs(r.err) }, line: ln(r.ts, [{ name: "E(θ)", values: r.Es }], { yTitle: "hartree", xTitle: "θ (°)", yMin: -1.9, yMax: -0.2 }) }; },
    qaoa(p) { const r = SC().qaoa(p); return { value: { ratio: r.ratio, pOpt: 100 * r.pOpt }, bars: { labels: r.labels, values: r.dist.map((x) => 100 * x), yMax: 100, yTitle: "%" } }; },
    plateau(p) { const r = SC().plateau({ n: p.n, layers: p.shallow ? 2 : 0, global: !p.local }); return { value: { log10v: r.log10v }, line: ln(r.ns, [{ name: "log₁₀ variance", values: r.log10vars }], { yTitle: "log₁₀(variance)", xTitle: "qubits", yMin: -4, yMax: 0 }) }; },
    surrogate(p) { const r = SC().surrogate(p); return { value: { err: r.err, calls: r.calls }, line: ln(r.xs, [{ name: "Quantum model", values: r.qm }, { name: "Surrogate", values: r.pred }], { yTitle: "output", xTitle: "x", yMin: -2, yMax: 2 }) }; },
    qubo(p) { const r = SC().qubo(p); return { value: { feasible: r.feasible, A: p.A, cost: r.cost }, line: ln(r.As, [{ name: "Valid (1) or not (0)", values: r.feas }], { yTitle: "valid", xTitle: "A", yMax: 1.2 }) }; },
    reservoir(p) { const r = SC().reservoir(p); return { value: { ratio: r.ratio, errQ: r.errQ }, bars: { labels: ["Quantum reservoir", "Linear model", "Same as now"], values: [r.errQ, r.errLin, r.errPersist], yTitle: "forecast error", digits: 3 } }; },
    chem(p) { const r = SC().chem(p); return { value: { qubits: r.qubits, log10dim: r.log10dim }, line: ln(r.ms, [{ name: "log₁₀ configurations", values: r.dims }], { yTitle: "log₁₀(size)", xTitle: "orbitals" }) }; },
    qcbm(p) { const r = SC().qcbm(p); return { value: { kl: r.kl }, line: ln(r.ep, [{ name: "KL divergence", values: r.Ks }], { yTitle: "KL", xTitle: "epoch" }) }; },
    qec(p) { const r = SC().qec(p); return { value: { log10pL: r.log10pL, physical: r.physical }, line: ln(r.ds, [{ name: "log₁₀ logical error", values: r.log10s }], { yTitle: "log₁₀(p_L)", xTitle: "distance", yMin: -16, yMax: 0 }) }; },
    budget(p) { const r = SC().budget(p); return { value: { hours: r.hours, log10total: r.log10total }, line: ln(r.ps, [{ name: "Hours", values: r.hrs }], { yTitle: "hours", xTitle: "parameters" }) }; },
  };
  window.IAMToyModels = M;

  // ------------------------------------------------------------------ gauge view
  function gauge(box, v, c) {
    const lo = c.gmin, hi = c.gmax, ang = (x) => Math.PI * (1 - (Math.max(lo, Math.min(hi, x)) - lo) / (hi - lo));
    let s = box.querySelector("svg.ch-gauge");
    if (!s) {
      box.innerHTML = ""; s = sv("svg", { viewBox: "0 0 320 190", class: "ch-gauge", role: "img" }, box);
      const arc = (a0, a1, r) => { const p = (a) => [160 + r * Math.cos(a), 150 - r * Math.sin(a)]; const [x0, y0] = p(a0), [x1, y1] = p(a1); return `M${x0},${y0} A${r},${r} 0 0 1 ${x1},${y1}`; };
      sv("path", { d: arc(Math.PI, 0, 110), stroke: css("--line"), "stroke-width": 22, fill: "none" }, s);
      let t0 = c.op === "<=" ? lo : c.op === ">=" ? c.target : c.target - c.tol, t1 = c.op === "<=" ? c.target : c.op === ">=" ? hi : c.target + c.tol;
      sv("path", { d: arc(ang(t0), ang(t1), 110), stroke: css("--land"), "stroke-width": 22, fill: "none", opacity: 0.55 }, s);
      [lo, (lo + hi) / 2, hi].forEach((x) => { const a = ang(x), t = sv("text", { x: 160 + 140 * Math.cos(a), y: 154 - 140 * Math.sin(a) + 4, "text-anchor": "middle", style: `font:12px var(--body);fill:${css("--muted")}` }, s); t.textContent = fmt(x, hi - lo < 10 ? 1 : 0); });
      const n = sv("g", { class: "needle" }, s);
      sv("line", { x1: 160, y1: 150, x2: 260, y2: 150, stroke: css("--ink"), "stroke-width": 5, "stroke-linecap": "round" }, n);
      sv("circle", { cx: 160, cy: 150, r: 10, fill: css("--ink") }, s);
      const lab = sv("text", { x: 160, y: 182, "text-anchor": "middle", style: `font:600 13px var(--body);fill:${css("--ink-soft")}` }, s); lab.textContent = "green band = goal";
    }
    $(".needle", s).style.transform = `rotate(${-(ang(v) * 180) / Math.PI}deg)`;
  }

  function hit(c, v) { return c.op === "<=" ? v <= c.target + 1e-9 : c.op === ">=" ? v >= c.target - 1e-9 : Math.abs(v - c.target) <= c.tol; }
  function burst(card) {
    if (reduce) return; const fx = h("div", { class: "ch-fx" }); card.append(fx);
    const cols = [css("--water"), css("--energy"), css("--land"), css("--economy"), css("--climate")];
    for (let i = 0; i < 36; i++) { const a = (Math.PI * 2 * i) / 36, r = 120 + Math.random() * 160; const p = h("i"); p.style.background = cols[i % cols.length]; p.style.setProperty("--x", Math.cos(a) * r + "px"); p.style.setProperty("--y", Math.sin(a) * r + "px"); p.style.animationDelay = Math.random() * 0.15 + "s"; fx.append(p); }
    setTimeout(() => fx.remove(), 1500);
  }
  const KEY = "qml-challenges";
  const store = { load() { try { return JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { return {}; } }, save(d) { try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) { } } };

  function countUp(el, to, d, unit) {
    const from = parseFloat(el.dataset.v || to); el.dataset.v = to;
    if (reduce || !isFinite(from)) { el.firstChild.textContent = fmt(to, d) + unit; return; }
    const t0 = performance.now(); const tick = (n) => { const t = Math.min(1, (n - t0) / 350); el.firstChild.textContent = fmt(from + (to - from) * t, d) + unit; if (t < 1) requestAnimationFrame(tick); }; requestAnimationFrame(tick);
  }

  function card(c, idx, mid, onScore) {
    const st = store.load(), key = `${mid}:${idx}`;
    const live = h("div", { class: "ch-live" }, h("span", {}, "–"), h("small", {}, c.metricLabel || ""));
    const view = h("div", { class: "ch-view" }), fb = h("div", { class: "ch-fb", "aria-live": "polite" });
    const params = Object.assign({}, c.fixed || {});
    let tries = 0, solved = !!st[key], predicted = !c.predict;
    const ctrls = c.controls.map((k) => {
      params[k.id] = k.value;
      if (k.type === "toggle") { const cb = h("input", { type: "checkbox" }); cb.checked = !!k.value; params[k.id] = cb.checked; cb.addEventListener("change", () => { params[k.id] = cb.checked; draw(); }); return h("div", { class: "ctrl" }, h("label", {}, cb, " " + k.label)); }
      const out = h("output"), inp = h("input", { type: "range", min: k.min, max: k.max, step: k.step || 1, value: k.value, "aria-label": k.label });
      const show = () => (out.textContent = fmt(+inp.value, k.digits || 0) + (k.unit || ""));
      inp.addEventListener("input", () => { params[k.id] = +inp.value; show(); draw(); }); show();
      const w = h("div", { class: "ctrl" }, h("label", {}, h("span", {}, k.label), out), inp, k.hint ? h("div", { class: "hint" }, k.hint) : null);
      w.inp = inp; w.k = k; return w;
    });
    const lockable = h("div", {}, ctrls);
    function draw() {
      const r = M[c.model](params), v = r.value[c.metric];
      countUp(live, v, c.digits || 0, c.unit || ""); live.classList.toggle("hit", hit(c, v));
      if (c.view === "gauge") gauge(view, v, c);
      else if (r.line && window.IAMChart) window.IAMChart.lineChart(view, Object.assign({ xTitle: c.xTitle || "", label: c.title }, r.line));
      else if (r.bars && window.IAMChart) window.IAMChart.barChart(view, Object.assign({ label: c.title }, r.bars));
      return v;
    }
    const stars = h("span", { class: "ch-stars", "aria-label": "stars" }, solved ? "★".repeat(st[key]) + "☆".repeat(3 - st[key]) : "");
    const check = h("button", { class: "btn", type: "button" }, "Check my answer");
    const hintB = h("button", { class: "btn quiet", type: "button", hidden: "" }, "Hint");
    const solB = h("button", { class: "btn quiet", type: "button", hidden: "" }, "Show a solution");
    const el = h("article", { class: "ch-card" + (solved ? " won" : "") },
      h("header", { class: "ch-head" }, h("span", { class: "ch-badge", html: icon(c.icon || "target") }), h("h4", {}, `Challenge ${idx + 1}: ${c.title}`), h("span", { class: "ch-level" }, c.level || "Core"), stars),
      h("div", { class: "ch-body" },
        h("div", {}, h("p", { class: "ch-goal", html: "<b>Goal:</b> " + c.goal }), lockable, h("div", { class: "ch-actions" }, check, hintB, solB), fb),
        h("div", {}, live, view)));
    // predict-first step
    if (c.predict) {
      lockable.style.opacity = 0.35; lockable.style.pointerEvents = "none"; check.disabled = true;
      const pq = h("div", { class: "q ch-predict" }, h("p", {}, h("b", {}, "Predict first: "), c.predict.q));
      const opts = h("div", { class: "opts" });
      c.predict.options.forEach((o, i) => opts.append(h("button", { class: "opt", type: "button", onclick: (e) => {
        if (predicted) return; predicted = true; $$(".opt", opts).forEach((b, j) => { b.disabled = true; if (j === c.predict.answer) b.classList.add("right"); });
        if (i !== c.predict.answer) e.currentTarget.classList.add("wrong");
        pq.append(h("p", { class: "small muted" }, (i === c.predict.answer ? "Good instinct. " : "Not quite, but now test it. ") + "Now use the sliders to check it with the model."));
        lockable.style.opacity = 1; lockable.style.pointerEvents = "auto"; check.disabled = false;
      } }, o)));
      pq.append(opts); lockable.before(pq);
    }
    check.addEventListener("click", () => {
      const v = draw(); tries++;
      if (hit(c, v)) {
        const s = Math.max(1, 4 - tries); if (!solved || s > (store.load()[key] || 0)) { const d = store.load(); d[key] = Math.max(s, d[key] || 0); store.save(d); }
        solved = true; el.classList.add("won"); stars.textContent = "★".repeat(store.load()[key]) + "☆".repeat(3 - store.load()[key]);
        fb.className = "ch-fb ok"; fb.innerHTML = `<b>Goal reached${tries === 1 ? " on the first try" : ""}.</b> ${c.explain}`; burst(el); onScore();
      } else {
        el.classList.remove("shake"); void el.offsetWidth; el.classList.add("shake");
        const dir = c.op === "<=" ? "too high" : c.op === ">=" ? "too low" : v > c.target ? "too high" : "too low";
        fb.className = "ch-fb no"; fb.innerHTML = `<b>Not yet:</b> ${c.metricLabel || "the result"} is ${fmt(v, c.digits || 0)}${c.unit || ""}, ${dir}. ${tries >= 1 && c.hint ? "Try the hint." : ""}`;
        if (c.hint) hintB.hidden = false; if (tries >= 3 && c.solution) solB.hidden = false;
      }
    });
    hintB.addEventListener("click", () => { fb.className = "ch-fb no"; fb.innerHTML = `<b>Hint:</b> ${c.hint}`; });
    solB.addEventListener("click", () => {
      Object.entries(c.solution).forEach(([k, val]) => { const w = ctrls.find((x) => x.k && x.k.id === k); if (w) { w.inp.value = val; w.inp.dispatchEvent(new Event("input")); } });
      fb.className = "ch-fb no"; fb.innerHTML = "<b>One solution is set on the sliders.</b> Press Check to confirm it, then try to find another.";
    });
    draw();
    return el;
  }

  function mountChallenges() {
    $$(".challenges[data-module]").forEach((root) => {
      const mid = root.dataset.module, list = (window.CHALLENGES || {})[mid]; if (!list) return;
      const ring = h("div", { class: "ch-score" }), cards = [];
      const upd = () => {
        const d = store.load(), got = list.reduce((a, _, i) => a + (d[`${mid}:${i}`] || 0), 0), max = list.length * 3, frac = got / max, C = 2 * Math.PI * 26;
        ring.innerHTML = `<svg class="ch-ring" viewBox="0 0 64 64"><circle class="bg" cx="32" cy="32" r="26"/><circle class="fg" cx="32" cy="32" r="26" stroke-dasharray="${C}" stroke-dashoffset="${C * (1 - frac)}"/><text x="32" y="37" text-anchor="middle">${got}/${max}</text></svg><div><b>Your simulation score</b><br><span class="small muted">${list.length} challenges · three stars for a first-try solve, fewer after misses. Saved in this browser.</span></div>`;
      };
      upd(); root.append(ring); list.forEach((c, i) => { const el = card(c, i, mid, upd); cards.push(el); root.append(el); });
    });
  }

  // ------------------------------------------------------------------ every quiz: progress bar, animations, celebration
  function quizFx() {
    $$(".quiz").forEach((qz) => {
      const items = $$(".q", qz); if (!items.length || qz.querySelector(".quiz-progress")) return;
      const bar = h("div", { class: "quiz-progress", "aria-hidden": "true" }, h("span")); qz.prepend(bar);
      const upd = () => { const n = items.filter((q) => q.dataset.done).length; bar.firstChild.style.width = (100 * n) / items.length + "%"; };
      qz.addEventListener("click", (e) => {
        const b = e.target.closest(".opt"); if (!b) return;
        setTimeout(() => {
          b.classList.add(b.classList.contains("wrong") ? "fx-wrong" : "fx-right"); upd();
          const res = $(".quiz-result", qz); if (res && !res.hidden && items.every((q) => q.dataset.done === "right")) { qz.style.position = "relative"; burst(qz); }
        }, 0);
      });
      const again = $(".quiz-again", qz); again && again.addEventListener("click", () => { setTimeout(upd, 0); $$(".opt", qz).forEach((o) => o.classList.remove("fx-right", "fx-wrong")); });
    });
  }

  // ------------------------------------------------------------------ concept-thread recall buttons and figure pause
  function misc() {
    $$(".thread-recall button").forEach((b) => b.addEventListener("click", () => { const r = b.closest(".thread-recall"); r.classList.toggle("open"); b.textContent = r.classList.contains("open") ? "Hide" : "Show answer"; }));
    $$(".figure-card .fig-play").forEach((b) => b.addEventListener("click", () => { const f = b.closest(".figure-card"); const p = f.classList.toggle("paused"); b.textContent = p ? "Play animation" : "Pause animation"; const s = f.querySelector("svg"); if (s && s.pauseAnimations) p ? s.pauseAnimations() : s.unpauseAnimations(); }));
  }
  function init() { mountChallenges(); quizFx(); misc(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
