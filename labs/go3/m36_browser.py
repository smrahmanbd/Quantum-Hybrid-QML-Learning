"""Module 3.6: Sampling from a Born machine and scoring with MMD (the in-browser example from the module page; NumPy only).
MMD needs only samples, which is all hardware provides. Training would lower it towards the sampling floor."""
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
rng = np.random.default_rng(9); n = 3
target = np.array([0.02, 0.10, 0.24, 0.10, 0.04, 0.14, 0.28, 0.08])
def born(th):                                   # two layers of RY and a ring of CNOTs
    psi = np.zeros(2**n); psi[0] = 1
    for layer in th:
        for q in range(n): psi = gate(psi, RY(layer[q]), q, n)
        for q in range(n): psi = cnot(psi, q, (q + 1) % n, n)
    return np.abs(psi)**2
def mmd(a, b):                                  # squared MMD between two sets of samples, Gaussian kernel on integers
    k = lambda u, v: np.exp(-(u[:, None] - v[None, :])**2 / 2.0)
    return k(a, a).mean() + k(b, b).mean() - 2 * k(a, b).mean()
data = rng.choice(8, 2000, p=target)
for name, th in [('random circuit', rng.uniform(0, 2*np.pi, (2, n))), ('second random circuit', rng.uniform(0, 2*np.pi, (2, n)))]:
    samples = rng.choice(8, 2000, p=born(th))
    print(f'{name:22s}: MMD^2 = {mmd(samples, data):.4f}')
print(f'data against fresh data: MMD^2 = {mmd(rng.choice(8, 2000, p=target), data):.4f}  (the floor set by sampling noise)')
