"""Module 2.5: A quantum kernel classifier with kernel ridge regression (the in-browser example from the module page; NumPy only).
The first part trains a kernel classifier (the kernel is computed exactly here); the second shows concentration as qubits grow."""
import numpy as np
rng = np.random.default_rng(4)
def kernel(A, B, scale=1.0):                      # fidelity kernel of the product angle-encoding map
    d = A[:, None, :] - B[None, :, :]
    return np.prod(np.cos(scale * d / 2)**2, axis=2)
X = rng.uniform(-1.5, 1.5, (120, 2)); y = np.where((X**2).sum(1) < 1.1, 1.0, -1.0)
Xtr, ytr, Xte, yte = X[:60], y[:60], X[60:], y[60:]
for scale in [0.3, 1.0, 2.0]:
    K = kernel(Xtr, Xtr, scale)
    alpha = np.linalg.solve(K + 1e-3*np.eye(60), ytr)
    pred = np.sign(kernel(Xte, Xtr, scale) @ alpha)
    print(f'encoding scale {scale:3.1f}: test accuracy {np.mean(pred == yte):.2f}, mean off-diagonal K = {(K.sum()-60)/(60*59):.3f}')
for n in [2, 8, 16]:
    Z = rng.uniform(0, 2*np.pi, (40, n)); K = kernel(Z, Z)
    print(f'{n:2d} qubits: mean kernel between random points = {(K.sum()-40)/(40*39):.2e}')
