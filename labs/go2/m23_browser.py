"""Module 2.3: A two-qubit classifier from scratch (the in-browser example from the module page; NumPy only).
Thirty epochs of parameter-shift training. It takes a few seconds in the browser because every gradient needs 16 extra circuits per point."""
import numpy as np
def gate(state, U, q, n):            # apply a 2x2 gate U to qubit q of an n-qubit state
    psi = np.moveaxis(state.reshape([2]*n), n-1-q, 0)
    psi = np.tensordot(U, psi, axes=1)
    return np.moveaxis(psi, 0, n-1-q).reshape(-1)
def cnot(state, c, t, n):
    psi = state.reshape([2]*n).copy(); idx = [slice(None)]*n; idx[n-1-c] = 1
    psi[tuple(idx)] = np.flip(psi[tuple(idx)], axis=(n-1-t) - (1 if t < c else 0))
    return psi.reshape(-1)
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
RY = lambda t: np.array([[np.cos(t/2), -np.sin(t/2)], [np.sin(t/2), np.cos(t/2)]])
RX = lambda t: np.array([[np.cos(t/2), -1j*np.sin(t/2)], [-1j*np.sin(t/2), np.cos(t/2)]])
def model(x, th):
    psi = np.zeros(4, complex); psi[0] = 1
    for l in range(len(th)):
        psi = gate(gate(psi, RX(2*x[0]), 0, 2), RX(2*x[1]), 1, 2)
        psi = gate(gate(psi, RY(th[l][0]), 0, 2), RY(th[l][1]), 1, 2)
        psi = cnot(psi, 0, 1, 2)
        psi = gate(gate(psi, RY(th[l][2]), 0, 2), RY(th[l][3]), 1, 2)
    return float(np.dot(np.abs(psi)**2, [1, -1, -1, 1]))
rng = np.random.default_rng(1)
X = rng.uniform(-1.5, 1.5, (60, 2)); y = np.where((X**2).sum(1) < 1.1, 1, -1)
Xtr, ytr, Xte, yte = X[:30], y[:30], X[30:], y[30:]
th = rng.uniform(-0.6, 0.6, (2, 4)); m = np.zeros_like(th); v = np.zeros_like(th)
for ep in range(1, 31):
    g = np.zeros_like(th)
    for x, t in zip(Xtr, ytr):
        o = model(x, th)
        for idx in np.ndindex(th.shape):
            a = th.copy(); b = th.copy(); a[idx] += np.pi/2; b[idx] -= np.pi/2
            g[idx] += 2*(o - t) * (model(x, a) - model(x, b)) / 2 / len(Xtr)
    m = 0.9*m + 0.1*g; v = 0.999*v + 0.001*g*g
    th -= 0.2 * (m/(1-0.9**ep)) / (np.sqrt(v/(1-0.999**ep)) + 1e-8)
acc = lambda A, t: np.mean([np.sign(model(x, th)) == s for x, s in zip(A, t)])
print(f'train accuracy {acc(Xtr, ytr):.2f}, test accuracy {acc(Xte, yte):.2f}')
