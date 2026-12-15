"""Module 1.7: Training with shot noise (the in-browser example from the module page; NumPy only).
More shots give a steadier result at a proportional cost."""
import numpy as np
rng = np.random.default_rng(0)
def measure(th, shots):                  # estimate <Z> = cos(th) from shots
    ones = rng.binomial(shots, (1 - np.cos(th)) / 2)
    return 1 - 2 * ones / shots
for shots in [10, 100, 1000]:
    th = 0.4
    for _ in range(30):
        slope = (measure(th + np.pi/2, shots) - measure(th - np.pi/2, shots)) / 2
        th -= 0.3 * 2 * (measure(th, shots) + 0.5) * slope
    print(f'{shots:>5} shots: final output {np.cos(th):+.3f} (target -0.500), runs used {30*3*shots:,}')
