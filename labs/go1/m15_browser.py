"""Module 1.5: A Bell state and its correlations (the in-browser example from the module page; NumPy only).
A 12-line simulator builds the Bell state and reaches 2√2."""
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
psi = np.zeros(4); psi[0] = 1
psi = cnot(gate(psi, H, 0, 2), 0, 1, 2)
print('amplitudes |00>,|01>,|10>,|11>:', np.round(psi, 3))
def E(a, b):                              # correlation for measurement angles a, b (degrees)
    s = gate(gate(psi, RY(-np.radians(a)), 0, 2), RY(-np.radians(b)), 1, 2)
    return float(np.dot(np.abs(s)**2, [1, -1, -1, 1]))
S = E(0, 45) + E(0, -45) + E(90, 45) - E(90, -45)
print('CHSH score S =', round(S, 3), ' (classical limit 2)')
