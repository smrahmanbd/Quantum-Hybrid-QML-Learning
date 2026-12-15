"""Module 1.4: Trace the circuit H, RZ(φ), H (the in-browser example from the module page; NumPy only).
Matrix multiplication is all a simulator does. The two columns agree."""
import numpy as np
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
for deg in [0, 60, 90, 180]:
    phi = np.radians(deg)
    P = np.diag([1, np.exp(1j*phi)])          # phase on the |1> branch
    psi = H @ P @ H @ np.array([1, 0])
    print(f'phase {deg:3d}: P(0) = {abs(psi[0])**2:.3f}   cos^2(phi/2) = {np.cos(phi/2)**2:.3f}')
