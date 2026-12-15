"""Module 3.3: the 3-bus, 3-charger assignment as a QUBO, solved exactly and with QAOA on the course simulator."""
import sys, os, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np
from qsim import gate, RX

C = np.array([[4, 2, 8], [4, 3, 7], [3, 1, 6]]); A = 5.0; n = 9
def energy(z):
    Xm = np.array([(z >> k) & 1 for k in range(n)]).reshape(3, 3)
    return (C * Xm).sum() + A * (((Xm.sum(1) - 1) ** 2).sum() + ((Xm.sum(0) - 1) ** 2).sum())
E = np.array([energy(z) for z in range(2 ** n)], dtype=float)
best = int(E.argmin()); print("exact optimum:", np.array([(best >> k) & 1 for k in range(n)]).reshape(3, 3).tolist(), "energy", E.min())

def qaoa(params):
    psi = np.ones(2 ** n, complex) / np.sqrt(2 ** n)
    for gamma, beta in np.reshape(params, (-1, 2)):
        psi = np.exp(-1j * gamma * E) * psi
        for q in range(n): psi = gate(psi, RX(2 * beta), q, n)
    p = np.abs(psi) ** 2
    return float(p @ E), float(p[best])

rng = np.random.default_rng(0)
for layers in [1, 2]:
    bestval = (1e9, None)
    for _ in range(300):                                   # random search stands in for the optimiser
        prm = rng.uniform(0, [0.6, np.pi / 2] * layers)
        val = qaoa(prm)
        if val[0] < bestval[0]: bestval = (val[0], val[1])
    print(f"QAOA p = {layers}: expected energy {bestval[0]:.2f} (optimum {E.min():.0f}, uniform average {E.mean():.1f}), probability of the optimum {bestval[1]:.3f} (uniform: {1/2**n:.4f})")
