"""Module 3.4: quantum reservoir computing for one-step traffic forecasting, against two baselines."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np
from qsim import zero, gate, cnot, RX, RY, RZ, expval_z

def series(seed, T=220, noise=0.05):
    rng = np.random.default_rng(seed); t = np.arange(T)
    return 0.5 + 0.28 * np.sin(2 * np.pi * t / 24) + 0.12 * np.sin(2 * np.pi * t / 6 + 1) * np.sin(2 * np.pi * t / 24) + noise * rng.standard_normal(T)

def reservoir_features(u, t, w, nq, ang):
    psi = zero(nq)
    for j in range(w - 1, -1, -1):
        psi = gate(psi, RY(np.pi * u[t - j]), 0, nq); k = 0
        for _ in range(2):                                   # two fixed random entangling layers
            for q in range(nq):
                psi = gate(psi, RX(ang[k]), q, nq); psi = gate(psi, RZ(ang[k + 1]), q, nq); k += 2
            for q in range(nq - 1): psi = cnot(psi, q, q + 1, nq)
    return [1.0] + [expval_z(psi, [q], nq) for q in range(nq)] + [expval_z(psi, [q, q + 1], nq) for q in range(nq - 1)]

def ridge(Ftr, ytr, Fte, lam=1e-4):
    return Fte @ np.linalg.solve(Ftr.T @ Ftr + lam * np.eye(Ftr.shape[1]), Ftr.T @ ytr)

rmse = lambda a, b: float(np.sqrt(np.mean((a - b) ** 2)))
w, nq, cut = 3, 4, 140; rows = []
for seed in range(5):
    u = series(seed); idx = np.arange(w, len(u) - 1); y = u[idx + 1]
    ang = np.random.default_rng(100 + seed).uniform(0, 2 * np.pi, 4 * nq)
    Fq = np.array([reservoir_features(u, t, w, nq, ang) for t in idx])
    Fl = np.column_stack([np.ones(len(idx))] + [u[idx - j] for j in range(w)])
    rows.append((rmse(ridge(Fq[:cut], y[:cut], Fq[cut:]), y[cut:]), rmse(ridge(Fl[:cut], y[:cut], Fl[cut:]), y[cut:]), rmse(u[idx][cut:], y[cut:])))
    print(f"seed {seed}: reservoir {rows[-1][0]:.3f}  linear {rows[-1][1]:.3f}  persistence {rows[-1][2]:.3f}")
m = np.mean(rows, 0); s = np.std(rows, 0)
print(f"mean +/- sd: reservoir {m[0]:.3f} +/- {s[0]:.3f}, linear {m[1]:.3f} +/- {s[1]:.3f}, persistence {m[2]:.3f} +/- {s[2]:.3f}")
