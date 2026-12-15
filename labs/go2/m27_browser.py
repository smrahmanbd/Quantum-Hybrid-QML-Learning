"""Module 2.7: QAOA with one layer on a 4-node ring (the in-browser example from the module page; NumPy only).
A grid search over the two angles stands in for the classical optimiser."""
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
edges = [(0, 1), (1, 2), (2, 3), (3, 0)]; n = 4
cut = np.array([sum(((z >> a) & 1) != ((z >> b) & 1) for a, b in edges) for z in range(2**n)])
RXg = lambda t: np.array([[np.cos(t/2), -1j*np.sin(t/2)], [-1j*np.sin(t/2), np.cos(t/2)]])
def expected_cut(gamma, beta):
    psi = np.ones(2**n, complex) / np.sqrt(2**n)      # H on every qubit
    psi = np.exp(-1j * gamma * cut) * psi             # cost step
    for q in range(n): psi = gate(psi, RXg(2*beta), q, n)
    p = np.abs(psi)**2
    return float(p @ cut), float(p[cut == cut.max()].sum())
grid = [(expected_cut(g, b), g, b) for g in np.linspace(0, np.pi, 64) for b in np.linspace(0, np.pi/2, 32)]
(best, popt), g, b = max(grid)
print(f'best expected cut {best:.3f} of {cut.max()} (ratio {best/cut.max():.3f}) at gamma = {g:.2f}, beta = {b:.2f}')
print(f'probability of sampling an optimal cut: {popt:.2f}; random guessing ratio: {cut.mean()/cut.max():.2f}')
