"""Module 1.3: Shots and standard error (the in-browser example from the module page; NumPy only).
Each row uses ten times more shots; the expected error shrinks by about 3.2 (the square root of ten)."""
import numpy as np
rng = np.random.default_rng(1)
p = np.sin(np.radians(60)/2)**2          # true P(1) = 0.25
for N in [100, 1000, 10000, 100000]:
    ones = rng.binomial(N, p)
    se = np.sqrt(p*(1-p)/N)
    print(f'{N:>6} shots: estimate {ones/N:.4f}, expected error +/- {se:.4f}')
