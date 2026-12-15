"""Module 2.8: Zero-noise extrapolation by hand (the in-browser example from the module page; NumPy only).
The raw value is biased low by noise; extrapolating to zero noise recovers most of the gap."""
import numpy as np
rng = np.random.default_rng(5)
ideal, c, shots = 0.80, 0.25, 4000          # true value; damping per unit of noise
def run(scale):                           # noisy expectation value at an amplified noise level
    mean = ideal * np.exp(-c * scale)
    ones = rng.binomial(shots, (1 - mean) / 2)
    return 1 - 2 * ones / shots
scales = np.array([1.0, 2.0, 3.0]); vals = np.array([run(s) for s in scales])
lin = np.polyfit(scales, vals, 1)[1]                       # straight line to zero noise
expo = np.exp(np.polyfit(scales, np.log(vals), 1)[1])       # exponential fit
print('measured at 1x, 2x, 3x noise:', np.round(vals, 3))
print(f'unmitigated error      {abs(vals[0]-ideal):.3f}')
print(f'linear extrapolation   {lin:.3f}  (error {abs(lin-ideal):.3f})')
print(f'exponential fit        {expo:.3f}  (error {abs(expo-ideal):.3f})')
