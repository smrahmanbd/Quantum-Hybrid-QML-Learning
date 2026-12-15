"""Module 3.6: train a three-qubit quantum circuit Born machine on a two-peaked target distribution."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np
from qsim import zero, gate, cnot, RY, RZ, probs

n = 3; target = np.array([0.02, 0.10, 0.24, 0.10, 0.04, 0.14, 0.28, 0.08])
def born(theta, layers):
    psi = zero(n); k = 0
    for _ in range(layers):
        for q in range(n):
            psi = gate(psi, RY(theta[k]), q, n); psi = gate(psi, RZ(theta[k + 1]), q, n); k += 2
        for q in range(n): psi = cnot(psi, q, (q + 1) % n, n)
    return probs(psi)

def train(layers, epochs=150, seed=0):
    rng = np.random.default_rng(seed); th = rng.uniform(-1, 1, 2 * n * layers)
    loss = lambda t: float(((born(t, layers) - target) ** 2).sum())
    m = np.zeros_like(th); v = np.zeros_like(th)
    for e in range(1, epochs + 1):
        g = np.array([(loss(th + 1e-4 * np.eye(len(th))[k]) - loss(th - 1e-4 * np.eye(len(th))[k])) / 2e-4 for k in range(len(th))])
        m = 0.9 * m + 0.1 * g; v = 0.999 * v + 0.001 * g * g
        th = th - 0.1 * (m / (1 - 0.9 ** e)) / (np.sqrt(v / (1 - 0.999 ** e)) + 1e-8)
    p = born(th, layers)
    return float((target * np.log(target / np.maximum(p, 1e-12))).sum()), p

for layers in [1, 2, 3, 4]:
    kls = [train(layers, seed=s)[0] for s in range(3)]
    print(f"{layers} layer(s), {2*n*layers:2d} parameters: KL divergence over 3 seeds = {np.round(kls, 4)}")
print("target :", target); print("learned:", np.round(train(2)[1], 3))
