"""Module 3.4: Leakage-free evaluation of any forecaster (the in-browser example from the module page; NumPy only).
A model that merely copies nearby hours looks excellent under a random split and fails under a time split. Always split time series by time."""
import numpy as np
rng = np.random.default_rng(8); T = 220; t = np.arange(T)
u = 0.5 + 0.28*np.sin(2*np.pi*t/24) + 0.12*np.sin(2*np.pi*t/6 + 1)*np.sin(2*np.pi*t/24) + 0.05*rng.standard_normal(T)
w = 3; idx = np.arange(w, T - 1); y = u[idx + 1]
F = np.column_stack([np.ones(len(idx))] + [u[idx - j] for j in range(w)])   # linear features: last 3 readings
def ridge(Ftr, ytr, Fte): return Fte @ np.linalg.solve(Ftr.T @ Ftr + 1e-4*np.eye(Ftr.shape[1]), Ftr.T @ ytr)
rmse = lambda a, b: np.sqrt(np.mean((a - b)**2))
def neighbours(tr, te):                              # a 'model' that copies the two training hours nearest in time
    return np.array([y[tr[np.argsort(np.abs(idx[tr] - idx[i]))[:2]]].mean() for i in te])
cut = 140; a = np.arange(len(idx)); perm = rng.permutation(len(idx))
for name, tr, te in [('split by time', a[:cut], a[cut:]), ('random split ', perm[:cut], perm[cut:])]:
    print(f'{name}: linear {rmse(ridge(F[tr], y[tr], F[te]), y[te]):.3f}   copy-the-neighbours {rmse(neighbours(tr, te), y[te]):.3f}   persistence {rmse(u[idx][te], y[te]):.3f}')
print('Under a random split, copying neighbouring hours looks like the best model: that is leakage.')
