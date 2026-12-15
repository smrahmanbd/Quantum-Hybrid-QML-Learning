"""Module 3.2: A classical surrogate of a quantum model (the in-browser example from the module page; NumPy only).
With K = L = 3 frequencies the classical surrogate reproduces the quantum model to machine precision from 12 samples."""
import numpy as np
RX = lambda t: np.array([[np.cos(t/2), -1j*np.sin(t/2)], [-1j*np.sin(t/2), np.cos(t/2)]])
RY = lambda t: np.array([[np.cos(t/2), -np.sin(t/2)], [np.sin(t/2), np.cos(t/2)]])
rng = np.random.default_rng(7); L = 3; th = rng.uniform(0, 2*np.pi, (L + 1, 2))
def qmodel(x):                               # a 'trained' one-qubit re-uploading model with L = 3
    psi = np.array([1, 0], complex)
    for l in range(L): psi = RX(x) @ RY(th[l, 0]) @ RX(th[l, 1]) @ psi
    psi = RY(th[L, 0]) @ psi
    return abs(psi[0])**2 - abs(psi[1])**2
feat = lambda x, K: np.concatenate([[1.0], *[[np.cos(k*x), np.sin(k*x)] for k in range(1, K + 1)]])
xs = np.linspace(-np.pi, np.pi, 12, endpoint=False)          # 12 calls to the quantum model
ys = np.array([qmodel(x) for x in xs]); xt = np.linspace(-3, 3, 200); yt = np.array([qmodel(x) for x in xt])
for K in [1, 2, 3, 4]:
    w = np.linalg.lstsq(np.array([feat(x, K) for x in xs]), ys, rcond=None)[0]
    err = np.sqrt(np.mean((np.array([feat(x, K) for x in xt]) @ w - yt)**2))
    print(f'surrogate with {K} frequencies: rms error {err:.2e}')
