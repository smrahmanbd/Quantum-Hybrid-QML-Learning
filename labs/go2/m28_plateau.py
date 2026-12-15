"""Module 2.8: gradient variance of random hardware-efficient circuits versus qubit number."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np
from qsim import zero, gate, cz, RY, RZ, expval_z

def circuit(theta, n, layers):
    psi = zero(n); k = 0
    for l in range(layers):
        for q in range(n):
            psi = gate(psi, RY(theta[k]), q, n); psi = gate(psi, RZ(theta[k + 1]), q, n); k += 2
        for q in range(l % 2, n - 1, 2): psi = cz(psi, q, q + 1, n)
    return psi

def grad_variance(n, layers, global_cost, samples=100, seed=0):
    rng = np.random.default_rng(seed); qubits = list(range(n)) if global_cost else [0]; g = []
    for _ in range(samples):
        th = rng.uniform(0, 2 * np.pi, 2 * n * layers); a = th.copy(); b = th.copy()
        a[0] += np.pi / 2; b[0] -= np.pi / 2                         # parameter-shift rule on the first angle
        g.append((expval_z(circuit(a, n, layers), qubits, n) - expval_z(circuit(b, n, layers), qubits, n)) / 2)
    return np.var(g)

print("qubits   deep+global   deep+local   shallow+local")
for n in [2, 4, 6, 8, 10]:
    print(f"{n:6d}   {grad_variance(n, n, True):.2e}     {grad_variance(n, n, False):.2e}     {grad_variance(n, 2, False):.2e}")
