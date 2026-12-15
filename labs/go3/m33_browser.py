"""Module 3.3: A charging assignment as a QUBO, solved by brute force (the in-browser example from the module page; NumPy only).
All 512 strings are checked. A real study would pass the same matrix to QAOA, an annealer and a MILP solver."""
import numpy as np, itertools
C = np.array([[4, 2, 8], [4, 3, 7], [3, 1, 6]])            # cost of bus i on charger j (illustrative)
def energy(x, A):
    X = np.array(x).reshape(3, 3)
    viol = ((X.sum(1) - 1)**2).sum() + ((X.sum(0) - 1)**2).sum()
    return (C * X).sum() + A * viol, (C * X).sum(), viol
for A in [0, 2, 3.5, 4, 8]:
    best = min(itertools.product([0, 1], repeat=9), key=lambda x: energy(x, A)[0])
    e, cost, viol = energy(best, A)
    print(f'A = {A:3}: best string {np.array(best).reshape(3, 3).tolist()} cost {cost}, violations {viol} -> {"valid" if viol == 0 else "INVALID"}')
print('variables for N buses and N chargers:', {N: N*N for N in [3, 10, 50]})
