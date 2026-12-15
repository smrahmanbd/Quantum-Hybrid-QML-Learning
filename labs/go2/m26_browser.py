"""Module 2.6: VQE for a two-qubit hydrogen model (the in-browser example from the module page; NumPy only).
VQE recovers the exact ground-state energy of this small model."""
import numpy as np
I = np.eye(2); Z = np.diag([1., -1.]); X = np.array([[0., 1.], [1., 0.]])
kron = np.kron                                   # kron(A, B): A on qubit 1, B on qubit 0
Ham = -1.0524*kron(I, I) + 0.3979*kron(I, Z) - 0.3979*kron(Z, I) - 0.0113*kron(Z, Z) + 0.1809*kron(X, X)
def state(th):                                   # cos(th/2)|01> + sin(th/2)|10>
    psi = np.zeros(4); psi[1] = np.cos(th/2); psi[2] = np.sin(th/2); return psi
E = lambda th: state(th) @ Ham @ state(th)
th = 0.0
for step in range(60):                           # gradient descent with the parameter-shift rule
    grad = (E(th + np.pi/2) - E(th - np.pi/2)) / 2
    th -= 0.8 * grad
exact = np.linalg.eigvalsh(Ham)[0]
print(f'Hartree-Fock energy  {E(0.0):.4f} Ha')
print(f'VQE energy           {E(th):.4f} Ha at theta = {np.degrees(th):.1f} deg')
print(f'exact ground state   {exact:.4f} Ha, VQE error {abs(1000*(E(th)-exact)):.3f} mHa')
