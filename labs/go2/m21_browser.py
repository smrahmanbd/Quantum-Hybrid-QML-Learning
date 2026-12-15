"""Module 2.1: A simulator in 12 lines (the in-browser example from the module page; NumPy only).
The functions gate and cnot are the whole engine. Change n and the gates to build your own circuits."""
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
n = 3
psi = np.zeros(2**n); psi[0] = 1
psi = gate(psi, H, 0, n)
psi = cnot(psi, 0, 1, n); psi = cnot(psi, 0, 2, n)        # GHZ state
probs = np.abs(psi)**2
print('non-zero outcomes:', {format(i, '03b'): round(float(p), 3) for i, p in enumerate(probs) if p > 1e-9})
z0 = sum(p * (1 if (i >> 0) & 1 == 0 else -1) for i, p in enumerate(probs))
print('<Z0> =', round(float(z0), 3), ' norm =', round(float(probs.sum()), 3))
rng = np.random.default_rng(0)
print('10 shots:', [format(i, '03b') for i in rng.choice(2**n, size=10, p=probs)])
