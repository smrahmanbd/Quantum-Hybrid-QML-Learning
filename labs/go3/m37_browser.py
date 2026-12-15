"""Module 3.7: Surface-code budget (the in-browser example from the module page; NumPy only).
Halving the physical error rate cuts the qubit bill sharply: hardware quality and code overhead trade against each other."""
import numpy as np
def budget(p, target, logical, pth=0.01):
    d = 3
    while 0.1 * (p / pth) ** ((d + 1) / 2) > target: d += 2
    return d, 2 * d * d, logical * 2 * d * d
for p in [0.005, 0.002, 0.001, 0.0005]:
    d, per, total = budget(p, 1e-12, 500)
    print(f'physical error {100*p:.2f}%: distance {d:3d}, {per:5d} physical per logical, {total:>10,} physical qubits for 500 logical')
