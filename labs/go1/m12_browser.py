"""Module 1.2: One qubit in NumPy (the in-browser example from the module page; NumPy only).
Change phi: the probabilities do not move. Change theta: they do."""
import numpy as np
theta, phi = np.radians(60), np.radians(90)
psi = np.array([np.cos(theta/2), np.exp(1j*phi)*np.sin(theta/2)])
probs = np.abs(psi)**2
print('amplitudes:', np.round(psi, 3))
print('P(0), P(1):', np.round(probs, 3))
print('<Z> =', round(probs[0] - probs[1], 3), '= cos(theta) =', round(np.cos(theta), 3))
