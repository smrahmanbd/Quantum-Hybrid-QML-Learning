"""Module 3.5: Problem size: qubits versus classical configurations (the in-browser example from the module page; NumPy only).
Qubits grow linearly; the exact classical problem grows exponentially. Around 18–22 orbitals is the practical exact limit."""
from math import comb, log10
print('orbitals  qubits   exact classical configurations')
for M in [2, 10, 18, 24, 54, 76, 150]:
    dim = comb(M, M // 2) ** 2                  # half filling: choose positions for up and down electrons
    print(f'{M:8d} {2*M:7d}   10^{log10(dim):5.1f}')
