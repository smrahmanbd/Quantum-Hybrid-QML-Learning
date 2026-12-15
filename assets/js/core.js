/* Numerical cores for "Quantum computing and hybrid quantum machine learning in three goes".
   Every explorer, every simulation challenge and the build-time checks call these same functions.
   A small exact statevector simulator sits at the top; all data are synthetic teaching data with fixed seeds. */
(function (root) {
  "use strict";
  const S = {};
  const rng = (seed) => () => ((seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296);
  const gauss = (R) => { let u = 0; while (u === 0) u = R(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * R()); };
  const lin = (a, b, n) => Array.from({ length: n }, (_, i) => a + ((b - a) * i) / (n - 1));
  const rmse = (a, b) => Math.sqrt(a.reduce((s, x, i) => s + (x - b[i]) ** 2, 0) / a.length);
  const rad = (d) => (d * Math.PI) / 180;
  function solve(A, b) {
    const n = b.length, M = A.map((r, i) => r.slice().concat([b[i]]));
    for (let c = 0; c < n; c++) {
      let p = c; for (let r = c + 1; r < n; r++) if (Math.abs(M[r][c]) > Math.abs(M[p][c])) p = r;
      [M[c], M[p]] = [M[p], M[c]]; const d = M[c][c] || 1e-12;
      for (let r = c + 1; r < n; r++) { const f = M[r][c] / d; if (f) for (let k = c; k <= n; k++) M[r][k] -= f * M[c][k]; }
    }
    const x = new Array(n).fill(0);
    for (let r = n - 1; r >= 0; r--) { let s = M[r][n]; for (let k = r + 1; k < n; k++) s -= M[r][k] * x[k]; x[r] = s / (M[r][r] || 1e-12); }
    return x;
  }
  function lstsq(Phi, y, ridge = 1e-9) {
    const m = Phi[0].length, A = Array.from({ length: m }, () => new Array(m).fill(0)), b = new Array(m).fill(0);
    Phi.forEach((row, i) => { for (let a = 0; a < m; a++) { b[a] += row[a] * y[i]; for (let c = 0; c < m; c++) A[a][c] += row[a] * row[c]; } });
    for (let a = 0; a < m; a++) A[a][a] += ridge;
    return solve(A, b);
  }
  // ---------------------------------------------------------------- statevector simulator (qubit 0 = least significant bit)
  const zero = (n) => { const N = 1 << n, s = { n, re: new Float64Array(N), im: new Float64Array(N) }; s.re[0] = 1; return s; };
  function g1(s, q, m) { // m = [a_re,a_im, b_re,b_im, c_re,c_im, d_re,d_im] for the 2x2 matrix [[a,b],[c,d]]
    const N = 1 << s.n, b = 1 << q;
    for (let i = 0; i < N; i++) if (!(i & b)) {
      const j = i | b, xr = s.re[i], xi = s.im[i], yr = s.re[j], yi = s.im[j];
      s.re[i] = m[0] * xr - m[1] * xi + m[2] * yr - m[3] * yi; s.im[i] = m[0] * xi + m[1] * xr + m[2] * yi + m[3] * yr;
      s.re[j] = m[4] * xr - m[5] * xi + m[6] * yr - m[7] * yi; s.im[j] = m[4] * xi + m[5] * xr + m[6] * yi + m[7] * yr;
    }
    return s;
  }
  const R2 = Math.SQRT1_2;
  const G = { H: [R2, 0, R2, 0, R2, 0, -R2, 0], X: [0, 0, 1, 0, 1, 0, 0, 0], Z: [1, 0, 0, 0, 0, 0, -1, 0], Y: [0, 0, 0, -1, 0, 1, 0, 0],
    RY: (t) => { const c = Math.cos(t / 2), s = Math.sin(t / 2); return [c, 0, -s, 0, s, 0, c, 0]; },
    RX: (t) => { const c = Math.cos(t / 2), s = Math.sin(t / 2); return [c, 0, 0, -s, 0, -s, c, 0]; },
    RZ: (t) => { const c = Math.cos(t / 2), s = Math.sin(t / 2); return [c, -s, 0, 0, 0, 0, c, s]; } };
  function cnot(s, c, t) { const N = 1 << s.n, cb = 1 << c, tb = 1 << t; for (let i = 0; i < N; i++) if ((i & cb) && !(i & tb)) { const j = i | tb; let x = s.re[i]; s.re[i] = s.re[j]; s.re[j] = x; x = s.im[i]; s.im[i] = s.im[j]; s.im[j] = x; } return s; }
  function cz(s, a, b) { const N = 1 << s.n, m = (1 << a) | (1 << b); for (let i = 0; i < N; i++) if ((i & m) === m) { s.re[i] = -s.re[i]; s.im[i] = -s.im[i]; } return s; }
  const probs = (s) => Array.from(s.re, (x, i) => x * x + s.im[i] * s.im[i]);
  const expZ = (s, mask) => { let e = 0; const N = 1 << s.n; for (let i = 0; i < N; i++) { let b = i & mask, par = 0; while (b) { par ^= 1; b &= b - 1; } e += (par ? -1 : 1) * (s.re[i] * s.re[i] + s.im[i] * s.im[i]); } return e; };
  S.util = { rng, gauss, lin, rmse, solve, lstsq, zero, g1, G, cnot, cz, probs, expZ };

  // ---------------------------------------------------------------- 1.1 how big is a quantum state?
  S.scale = ({ n = 10 }) => {
    const ns = lin(1, 60, 60), gib = (k) => (16 * Math.pow(2, k)) / Math.pow(2, 30);
    const g = gib(n), where = g <= 16 ? "a laptop" : g <= 1024 ? "a large server" : g <= 5e6 ? "the largest supercomputers" : "no classical computer";
    return { ns, log10bytes: ns.map((k) => Math.log10(16 * Math.pow(2, k))), amps: Math.pow(2, n), gib: g, where };
  };
  // ---------------------------------------------------------------- 1.2 one qubit on the Bloch sphere
  S.qubit = ({ theta = 60, phi = 0 }) => {
    const t = rad(theta), f = rad(phi), s = g1(g1(zero(1), 0, G.RY(t)), 0, G.RZ(f)), p = probs(s);
    return { p0: p[0], p1: p[1], z: Math.cos(t), x: Math.sin(t) * Math.cos(f), y: Math.sin(t) * Math.sin(f), ths: lin(0, 180, 91), p1s: lin(0, 180, 91).map((d) => Math.sin(rad(d) / 2) ** 2) };
  };
  // ---------------------------------------------------------------- 1.3 measurement and shots
  S.shots = ({ theta = 60, shots = 100, seed = 3 }) => {
    const p1 = Math.sin(rad(theta) / 2) ** 2, R = rng(seed + 17), ks = [], est = [];
    let ones = 0; const step = Math.max(1, Math.floor(shots / 100));
    for (let k = 1; k <= shots; k++) { if (R() < p1) ones++; if (k % step === 0 || k === shots) { ks.push(k); est.push(ones / k); } }
    const se = Math.sqrt((p1 * (1 - p1)) / shots);
    return { p1, est: ones / shots, err: Math.abs(ones / shots - p1), se, ks, ests: est, ones };
  };
  // ---------------------------------------------------------------- 1.4 interference: H, phase, H
  S.interfere = ({ phi = 0, peek = false }) => {
    const f = (d) => { const s = g1(g1(g1(zero(1), 0, G.H), 0, G.RZ(rad(d))), 0, G.H); return probs(s)[0]; };
    const ph = lin(0, 360, 121);
    return { p0: peek ? 0.5 : f(phi), phs: ph, p0s: ph.map((d) => (peek ? 0.5 : f(d))) };
  };
  // ---------------------------------------------------------------- 1.5 entanglement and the CHSH test
  S.bell = ({ b = 45, entangled = true }) => {
    const E = (a, c) => { // correlation of measurements along angles a and c in the X–Z plane
      const s = zero(2); if (entangled) { g1(s, 0, G.H); cnot(s, 0, 1); }
      g1(s, 0, G.RY(-rad(a))); g1(s, 1, G.RY(-rad(c))); return expZ(s, 3);
    };
    const Sv = (x) => E(0, x) + E(0, -x) + E(90, x) - E(90, -x), bs = lin(0, 90, 91);
    return { S: Sv(b), Es: [E(0, b), E(0, -b), E(90, b), E(90, -b)], bs, Ss: bs.map(Sv), bound: 2 };
  };
  // ---------------------------------------------------------------- 1.6 / 1.7 a one-qubit model trained in a hybrid loop
  S.train1 = ({ lr = 0.3, steps = 30, shots = 0, target = -0.5, theta0 = 0.4, seed = 5 }) => {
    const R = rng(seed + 101), f = (t) => expZ(g1(zero(1), 0, G.RY(t)), 1);
    const meas = (t) => { const v = f(t); if (!shots) return v; const p1 = (1 - v) / 2; let k = 0; for (let i = 0; i < shots; i++) if (R() < p1) k++; return 1 - (2 * k) / shots; };
    let th = theta0; const its = [], Ls = [], ths = [];
    for (let i = 0; i <= steps; i++) {
      its.push(i); ths.push(th); Ls.push((f(th) - target) ** 2); if (i === steps) break;
      const grad = 2 * (meas(th) - target) * (meas(th + Math.PI / 2) - meas(th - Math.PI / 2)) / 2;
      th -= lr * grad;
    }
    return { its, Ls, ths, loss: Ls[Ls.length - 1], out: f(th), runs: steps * 3 * Math.max(shots, 1), best: 0 };
  };
  // ---------------------------------------------------------------- 1.8 / 3.1 noise, depth and the useful frontier
  S.frontier = ({ n = 20, depth = 20, p = 0.5 }) => {
    const gates = (n * depth) / 2, e = p / 100, fid = Math.pow(1 - e, gates), ds = lin(1, 200, 200);
    const gib = (16 * Math.pow(2, n)) / Math.pow(2, 30), simulable = n <= 50;
    const zone = fid < 0.01 ? "noise wins: the output is nearly random" : simulable ? "works, but a classical computer can simulate it exactly" : "beyond exact simulation and still above the noise";
    return { gates, fid, ds, fids: ds.map((d) => Math.pow(1 - e, (n * d) / 2)), simulable, gib, zone, overhead: 1 / (fid * fid), maxDepth: Math.log(0.1) / Math.log(1 - e) / (n / 2) };
  };
  // ---------------------------------------------------------------- 2.1 a two-qubit circuit playground
  S.circuit = ({ ops = ["H0", "CX01"], theta = 90 }) => {
    const s = zero(2);
    ops.forEach((o) => { if (o === "H0") g1(s, 0, G.H); else if (o === "H1") g1(s, 1, G.H); else if (o === "X0") g1(s, 0, G.X); else if (o === "X1") g1(s, 1, G.X); else if (o === "Z0") g1(s, 0, G.Z);
      else if (o === "RY0") g1(s, 0, G.RY(rad(theta))); else if (o === "RY1") g1(s, 1, G.RY(rad(theta))); else if (o === "CX01") cnot(s, 0, 1); else if (o === "CX10") cnot(s, 1, 0); else if (o === "CZ") cz(s, 0, 1); });
    const p = probs(s); // index = q1 q0
    return { p, labels: ["00", "01", "10", "11"], bell: p[0] + p[3] - Math.abs(p[0] - p[3]), amps: Array.from(s.re) };
  };
  // ---------------------------------------------------------------- 2.2 data re-uploading: a quantum model is a Fourier series
  const ftargets = { two: (x) => 0.6 * Math.sin(x) + 0.4 * Math.sin(3 * x), step: (x) => (Math.sin(x) > 0 ? 0.8 : -0.8), smooth: (x) => 0.8 * Math.cos(x) };
  S.fourier = ({ L = 1, target = "two" }) => {
    const g = ftargets[target], xs = lin(-Math.PI, Math.PI, 121), feat = (x) => { const r = [1]; for (let k = 1; k <= L; k++) r.push(Math.cos(k * x), Math.sin(k * x)); return r; };
    const w = lstsq(xs.map(feat), xs.map(g), 1e-9), pred = xs.map((x) => feat(x).reduce((s, v, i) => s + v * w[i], 0));
    return { xs, truth: xs.map(g), pred, err: rmse(pred, xs.map(g)), freqs: L };
  };
  // ---------------------------------------------------------------- 2.3 a variational quantum classifier (2 qubits, exact simulation)
  function vqcData(seed, n) { const R = rng(seed), X = [], y = []; for (let i = 0; i < n; i++) { const a = (R() * 2 - 1) * 1.5, b = (R() * 2 - 1) * 1.5; X.push([a, b]); y.push(a * a + b * b < 1.1 ? 1 : -1); } return { X, y }; }
  function vqcOut(x, th, layers) {
    const s = zero(2); let k = 0;
    for (let l = 0; l < layers; l++) { g1(s, 0, G.RX(x[0] * 2)); g1(s, 1, G.RX(x[1] * 2)); g1(s, 0, G.RY(th[k++])); g1(s, 1, G.RY(th[k++])); cnot(s, 0, 1); g1(s, 0, G.RY(th[k++])); g1(s, 1, G.RY(th[k++])); }
    return expZ(s, 3);
  }
  S.vqc = ({ layers = 2, epochs = 40, lr = 0.2, seed = 7 }) => {
    const tr = vqcData(seed, 40), te = vqcData(seed + 99, 60), P = 4 * layers, R = rng(seed + 5), th = Array.from({ length: P }, () => (R() * 2 - 1) * 0.6);
    const loss = (t) => tr.X.reduce((s, x, i) => s + (vqcOut(x, t, layers) - tr.y[i]) ** 2, 0) / tr.X.length;
    const acc = (d, t) => d.X.reduce((s, x, i) => s + (Math.sign(vqcOut(x, t, layers)) === d.y[i] ? 1 : 0), 0) / d.X.length;
    const m = new Array(P).fill(0), v = new Array(P).fill(0), Ls = [loss(th)], ep = [0];
    for (let e = 1; e <= epochs; e++) {
      const g = new Array(P).fill(0);
      tr.X.forEach((x, i) => { const o = vqcOut(x, th, layers); for (let k = 0; k < P; k++) { const a = th.slice(), b = th.slice(); a[k] += Math.PI / 2; b[k] -= Math.PI / 2; g[k] += (2 * (o - tr.y[i]) * (vqcOut(x, a, layers) - vqcOut(x, b, layers))) / 2 / tr.X.length; } });
      for (let k = 0; k < P; k++) { m[k] = 0.9 * m[k] + 0.1 * g[k]; v[k] = 0.999 * v[k] + 0.001 * g[k] * g[k]; th[k] -= (lr * (m[k] / (1 - Math.pow(0.9, e)))) / (Math.sqrt(v[k] / (1 - Math.pow(0.999, e))) + 1e-8); }
      Ls.push(loss(th)); ep.push(e);
    }
    const grid = []; for (let i = 0; i < 21; i++) for (let j = 0; j < 21; j++) { const x = [-1.5 + 0.15 * j, -1.5 + 0.15 * i]; grid.push([x[0], x[1], vqcOut(x, th, layers)]); }
    return { ep, Ls, loss: Ls[Ls.length - 1], accTrain: acc(tr, th), accTest: acc(te, th), params: P, train: tr, grid, evals: epochs * 40 * (2 * P + 1) };
  };
  // ---------------------------------------------------------------- 2.4 gradients on hardware: parameter shift versus finite differences
  S.pshift = ({ shots = 200, eps = 0.1, theta = 60 }) => {
    const t = rad(theta), f = Math.cos, vr = (a) => (1 - Math.cos(a) ** 2) / shots, exact = -Math.sin(t);
    const fd = (e) => { const est = (f(t + e) - f(t - e)) / (2 * e); return Math.sqrt((vr(t + e) + vr(t - e)) / (4 * e * e) + (est - exact) ** 2); };
    const ps = Math.sqrt((vr(t + Math.PI / 2) + vr(t - Math.PI / 2)) / 4), es = lin(0.01, 1.57, 80);
    return { exact, errPS: ps, errFD: fd(eps), es, fds: es.map(fd), pss: es.map(() => ps), ratio: fd(eps) / ps };
  };
  // ---------------------------------------------------------------- 2.5 quantum kernels and exponential concentration
  S.qkernel = ({ n = 4, scale = 1, seed = 2 }) => {
    const R = rng(seed + 31), m = 24, X = Array.from({ length: m }, () => Array.from({ length: n }, () => R() * 2 * Math.PI));
    const k = (a, b) => a.reduce((s, x, i) => s * Math.cos(((x - b[i]) * scale) / 2) ** 2, 1);
    let sum = 0, c = 0; const vals = []; for (let i = 0; i < m; i++) for (let j = i + 1; j < m; j++) { const v = k(X[i], X[j]); sum += v; c++; vals.push(v); }
    const mean = sum / c, sd = Math.sqrt(vals.reduce((s, v) => s + (v - mean) ** 2, 0) / c), ns = lin(1, 20, 20);
    const theory = (q) => Math.pow(0.5 + 0.5 * Math.pow(Math.sin(Math.PI * scale) / (Math.PI * scale), 2), q);
    return { mean, sd, shots: Math.ceil((100 * (1 - mean)) / Math.max(mean, 1e-12)), ns, means: ns.map(theory), log10mean: Math.log10(mean) };
  };
  // ---------------------------------------------------------------- 2.6 VQE on a two-qubit hydrogen-like Hamiltonian
  const HC = { II: -1.0524, ZI: -0.3979, IZ: 0.3979, ZZ: -0.0113, XX: 0.1809 }; // H2 at 0.735 Å in a reduced two-qubit form (illustrative precision)
  function vqeE(t) { // state cos(t/2)|01> + sin(t/2)|10>
    const s = zero(2); g1(s, 0, G.X); g1(s, 1, G.RY(t)); cnot(s, 1, 0);
    const zi = expZ(s, 2), iz = expZ(s, 1), zz = expZ(s, 3), h = { n: 2, re: s.re.slice(), im: s.im.slice() }; g1(h, 0, G.H); g1(h, 1, G.H);
    return { E: HC.II + HC.ZI * zi + HC.IZ * iz + HC.ZZ * zz + HC.XX * expZ(h, 3), parts: [zi, iz, zz, expZ(h, 3)] };
  }
  S.vqe = ({ theta = 0, shots = 0, seed = 4 }) => {
    const ts = lin(-180, 180, 181), Es = ts.map((d) => vqeE(rad(d)).E), fine = lin(-180, 180, 3601), Ef = fine.map((d) => vqeE(rad(d)).E), Emin = Math.min(...Ef), tbest = fine[Ef.indexOf(Emin)], r = vqeE(rad(theta));
    let E = r.E; if (shots) { const R = rng(seed + 7); E += (gauss(R) * 0.45) / Math.sqrt(shots); }
    return { ts, Es, E, Emin, tbest, err: (E - Emin) * 1000, hf: vqeE(0).E, corr: (vqeE(0).E - Emin) * 1000 };
  };
  // ---------------------------------------------------------------- 2.7 QAOA for MaxCut
  const GRAPHS = { ring4: { n: 4, e: [[0, 1], [1, 2], [2, 3], [3, 0]] }, house: { n: 5, e: [[0, 1], [1, 2], [2, 3], [3, 0], [0, 4], [1, 4]] }, tri: { n: 3, e: [[0, 1], [1, 2], [2, 0]] } };
  const cutOf = (g, z) => g.e.reduce((c, [a, b]) => c + (((z >> a) & 1) !== ((z >> b) & 1) ? 1 : 0), 0);
  S.qaoa = ({ gamma = 0.5, beta = 0.3, graph = "ring4", gamma2 = 0, beta2 = 0 }) => {
    const g = GRAPHS[graph], N = 1 << g.n, s = zero(g.n); for (let q = 0; q < g.n; q++) g1(s, q, G.H);
    const layer = (ga, be) => { for (let z = 0; z < N; z++) { const a = -ga * cutOf(g, z), c = Math.cos(a), d = Math.sin(a), xr = s.re[z], xi = s.im[z]; s.re[z] = c * xr - d * xi; s.im[z] = c * xi + d * xr; } for (let q = 0; q < g.n; q++) g1(s, q, G.RX(2 * be)); };
    layer(gamma, beta); if (gamma2 || beta2) layer(gamma2, beta2);
    const p = probs(s); let ex = 0, best = 0; for (let z = 0; z < N; z++) best = Math.max(best, cutOf(g, z));
    const dist = new Array(best + 1).fill(0); p.forEach((v, z) => { const c = cutOf(g, z); ex += v * c; dist[c] += v; });
    return { ratio: ex / best, pOpt: dist[best], dist, best, labels: dist.map((_, c) => "cut " + c), random: g.e.length / 2 / best };
  };
  // ---------------------------------------------------------------- 2.8 barren plateaus: gradient variance versus qubits
  function hea(n, layers, th) { const s = zero(n); let k = 0; for (let l = 0; l < layers; l++) { for (let q = 0; q < n; q++) { g1(s, q, G.RY(th[k++])); g1(s, q, G.RZ(th[k++])); } for (let q = l % 2; q + 1 < n; q += 2) cz(s, q, q + 1); } return s; }
  function gradVar(n, layers, global, samples, seed) {
    const R = rng(seed + 13 * n + layers), P = 2 * n * layers, mask = global ? (1 << n) - 1 : 1; let s1 = 0, s2 = 0;
    for (let t = 0; t < samples; t++) { const th = Array.from({ length: P }, () => R() * 2 * Math.PI), a = th.slice(), b = th.slice(); a[0] += Math.PI / 2; b[0] -= Math.PI / 2; const g = (expZ(hea(n, layers, a), mask) - expZ(hea(n, layers, b), mask)) / 2; s1 += g; s2 += g * g; }
    return s2 / samples - (s1 / samples) ** 2;
  }
  S.plateau = ({ n = 6, layers = 6, global = true, seed = 1 }) => {
    const ns = [2, 3, 4, 5, 6, 7, 8, 9, 10], L = (k) => (layers > 0 ? layers : k), vars = ns.map((k) => gradVar(k, L(k), global, 60, seed));
    const v = gradVar(n, L(n), global, 120, seed);
    return { ns, vars, log10vars: vars.map((x) => Math.log10(Math.max(x, 1e-12))), v, log10v: Math.log10(Math.max(v, 1e-12)), shots: Math.ceil(1 / Math.max(v, 1e-12)) };
  };
  // ---------------------------------------------------------------- 3.2 a classical surrogate of a trained quantum model
  S.surrogate = ({ L = 4, K = 2, m = 30, shots = 0, seed = 6 }) => {
    const R = rng(seed + 3), c = [0.1]; for (let k = 1; k <= L; k++) c.push((R() * 2 - 1) / k, (R() * 2 - 1) / k);
    const feat = (x, d) => { const r = [1]; for (let k = 1; k <= d; k++) r.push(Math.cos(k * x), Math.sin(k * x)); return r; }, q = (x) => feat(x, L).reduce((s, v, i) => s + v * c[i], 0);
    const xm = lin(-Math.PI, Math.PI * (1 - 2 / m), m), ym = xm.map((x) => q(x) + (shots ? gauss(R) / Math.sqrt(shots) : 0));
    const w = lstsq(xm.map((x) => feat(x, K)), ym, 1e-6), xs = lin(-Math.PI, Math.PI, 161), pred = xs.map((x) => feat(x, K).reduce((s, v, i) => s + v * w[i], 0));
    return { xs, qm: xs.map(q), pred, err: rmse(pred, xs.map(q)), pts: [xm, ym], calls: m };
  };
  // ---------------------------------------------------------------- 3.3 QUBO for a charging assignment
  S.qubo = ({ A = 1, n = 3 }) => {
    const C = [[4, 2, 8], [4, 3, 7], [3, 1, 6]], N = 1 << 9; let best = null, e0 = Infinity, e1 = Infinity, emax = -Infinity;
    const cost = (z) => { let c = 0, pen = 0; for (let i = 0; i < 3; i++) { let r = 0, col = 0; for (let j = 0; j < 3; j++) { if ((z >> (3 * i + j)) & 1) { c += C[i][j]; r++; } if ((z >> (3 * j + i)) & 1) col++; } pen += (r - 1) ** 2 + (col - 1) ** 2; } return [c, pen]; };
    let opt = Infinity; for (let z = 0; z < N; z++) { const [c, pen] = cost(z); if (pen === 0) opt = Math.min(opt, c); const e = c + A * pen; if (e < e0) { e1 = e0; e0 = e; best = [z, c, pen]; } else if (e < e1) e1 = e; emax = Math.max(emax, e); }
    const As = lin(0, 12, 49), feas = As.map((a) => { let b = Infinity, bp = 0; for (let z = 0; z < N; z++) { const [c, pen] = cost(z), e = c + a * pen; if (e < b) { b = e; bp = pen; } } return bp === 0 ? 1 : 0; });
    return { feasible: best[2] === 0 ? 1 : 0, cost: best[1], opt, violations: best[2], As, feas, vars: n * n, assign: best[0] };
  };
  // ---------------------------------------------------------------- 3.4 a quantum reservoir for a traffic-like time series
  S.reservoir = ({ nq = 4, w = 3, noise = 0.05, seed = 8 }) => {
    const R = rng(seed + 1), T = 220, u = []; for (let t = 0; t < T; t++) u.push(0.5 + 0.28 * Math.sin((2 * Math.PI * t) / 24) + 0.12 * Math.sin((2 * Math.PI * t) / 6 + 1) * Math.sin((2 * Math.PI * t) / 24) + noise * gauss(R));
    const Rr = rng(77), ang = Array.from({ length: 3 * nq * 2 }, () => Rr() * 2 * Math.PI);
    const feats = (t) => { const s = zero(nq); for (let j = w - 1; j >= 0; j--) { g1(s, 0, G.RY(Math.PI * u[t - j])); let k = 0; for (let l = 0; l < 2; l++) { for (let q = 0; q < nq; q++) { g1(s, q, G.RX(ang[k++])); g1(s, q, G.RZ(ang[k++])); } for (let q = 0; q + 1 < nq; q++) cnot(s, q, q + 1); k += nq; } } const f = [1]; for (let q = 0; q < nq; q++) f.push(expZ(s, 1 << q)); for (let q = 0; q + 1 < nq; q++) f.push(expZ(s, 3 << q)); return f; };
    const lf = (t) => { const f = [1]; for (let j = 0; j < w; j++) f.push(u[t - j]); return f; };
    const idx = []; for (let t = w; t < T - 1; t++) idx.push(t); const ntr = 140, tr = idx.slice(0, ntr), te = idx.slice(ntr);
    const fit = (F) => { const wv = lstsq(tr.map(F), tr.map((t) => u[t + 1]), 1e-4); return te.map((t) => F(t).reduce((s, v, i) => s + v * wv[i], 0)); };
    const yq = fit(feats), yl = fit(lf), yt = te.map((t) => u[t + 1]), yp = te.map((t) => u[t]);
    return { ts: te, truth: yt, q: yq, linear: yl, errQ: rmse(yq, yt), errLin: rmse(yl, yt), errPersist: rmse(yp, yt), ratio: rmse(yq, yt) / rmse(yl, yt), nfeat: 2 * nq };
  };
  // ---------------------------------------------------------------- 3.5 how large is a chemistry problem?
  S.chem = ({ orbitals = 10 }) => {
    const lf = (k) => { let s = 0; for (let i = 2; i <= k; i++) s += Math.log10(i); return s; }, binom10 = (a, b) => lf(a) - lf(b) - lf(a - b);
    const ms = lin(2, 80, 79), dim = (M) => 2 * binom10(M, Math.floor(M / 2));
    return { qubits: 2 * orbitals, log10dim: dim(orbitals), terms: Math.round(Math.pow(2 * orbitals, 4) / 8), ms, dims: ms.map(dim), classical: dim(orbitals) <= 12 ? "exact classical solution feasible" : "beyond exact classical solution; approximations needed" };
  };
  // ---------------------------------------------------------------- 3.6 a quantum circuit Born machine learns a distribution
  S.qcbm = ({ layers = 2, epochs = 60, seed = 9 }) => {
    const n = 3, tgt = [0.02, 0.1, 0.24, 0.1, 0.04, 0.14, 0.28, 0.08], P = 2 * n * layers, R = rng(seed + 2), th = Array.from({ length: P }, () => (R() * 2 - 1) * 1.0);
    const pr = (t) => { const s = zero(n); let k = 0; for (let l = 0; l < layers; l++) { for (let q = 0; q < n; q++) { g1(s, q, G.RY(t[k++])); g1(s, q, G.RZ(t[k++])); } for (let q = 0; q < n; q++) cnot(s, q, (q + 1) % n); } for (let q = 0; q < n; q++) g1(s, q, G.RY(0)); return probs(s); };
    const loss = (t) => pr(t).reduce((s, p, i) => s + (p - tgt[i]) ** 2, 0), kl = (t) => pr(t).reduce((s, p, i) => s + tgt[i] * Math.log(tgt[i] / Math.max(p, 1e-9)), 0);
    const m = new Array(P).fill(0), v = new Array(P).fill(0), ep = [0], Ks = [kl(th)];
    for (let e = 1; e <= epochs; e++) { for (let k = 0; k < P; k++) { const a = th.slice(), b = th.slice(); a[k] += 1e-4; b[k] -= 1e-4; const g = (loss(a) - loss(b)) / 2e-4; m[k] = 0.9 * m[k] + 0.1 * g; v[k] = 0.999 * v[k] + 0.001 * g * g; th[k] -= (0.1 * (m[k] / (1 - Math.pow(0.9, e)))) / (Math.sqrt(v[k] / (1 - Math.pow(0.999, e))) + 1e-8); } ep.push(e); Ks.push(kl(th)); }
    return { ep, Ks, kl: Ks[Ks.length - 1], p: pr(th), tgt, labels: ["000", "001", "010", "011", "100", "101", "110", "111"], params: P };
  };
  // ---------------------------------------------------------------- 3.7 error correction: physical qubits per logical qubit (surface-code rule of thumb)
  S.qec = ({ p = 0.1, d = 11, logical = 100 }) => {
    const pth = 1.0, pL = (k) => 0.1 * Math.pow(p / pth, (k + 1) / 2), ds = [3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27];
    return { pL: pL(d), log10pL: Math.log10(pL(d)), perLogical: 2 * d * d, physical: logical * 2 * d * d, ds, log10s: ds.map((k) => Math.log10(pL(k))), below: p < pth };
  };
  // ---------------------------------------------------------------- 3.8 the shot budget of a hybrid experiment
  S.budget = ({ params = 20, shots = 1000, iters = 100, batch = 20, ms = 1 }) => {
    const circuits = iters * batch * (2 * params + 1), total = circuits * shots, hours = (total * ms) / 3.6e6, ps = lin(2, 200, 100);
    return { circuits, total, hours, ps, hrs: ps.map((k) => (iters * batch * (2 * k + 1) * shots * ms) / 3.6e6), log10total: Math.log10(total) };
  };
  root.QML = S;
  if (typeof module !== "undefined") module.exports = S;
})(typeof window !== "undefined" ? window : globalThis);
