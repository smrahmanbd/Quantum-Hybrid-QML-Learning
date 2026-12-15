"""Module 1.8: How many gates can you afford? (the in-browser example from the module page; NumPy only).
Lowering the error rate tenfold buys ten times more gates: the reason hardware teams chase 'three nines' and beyond."""
import numpy as np
for p in [0.01, 0.005, 0.001, 0.0001]:
    G10 = np.log(0.1) / np.log(1 - p)        # gates until only 10% of runs are error-free
    print(f'error per gate {100*p:5.2f}%: F(1000 gates) = {(1-p)**1000:8.5f},  10% reached after {G10:8.0f} gates')
