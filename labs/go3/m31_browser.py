"""Module 3.1: Map a proposal: simulable, noisy or in the window? (the in-browser example from the module page; NumPy only).
A back-of-envelope screen. Real boundaries depend on circuit structure and on better classical simulators."""
import numpy as np
def place(n, depth, p):
    gates = n * depth / 2
    fid = (1 - p) ** gates
    where = 'noise-dominated' if fid < 0.01 else ('exactly simulable' if n <= 50 else 'in the window')
    return gates, fid, where
for n, d, p in [(12, 10, 0.003), (100, 30, 0.001), (150, 150, 0.003), (127, 60, 0.001)]:
    g, f, w = place(n, d, p)
    print(f'{n:3d} qubits x {d:3d} layers at {100*p:.1f}% error: {g:6.0f} gates, error-free runs {f:9.2e}, mitigation overhead x{1/f**2:9.2e} -> {w}')
