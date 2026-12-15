"""Module 2.6: VQE for the two-qubit hydrogen model in PennyLane."""
import pennylane as qml
from pennylane import numpy as np

coeffs = [-1.0524, 0.3979, -0.3979, -0.0113, 0.1809]
ops = [qml.Identity(0), qml.PauliZ(0), qml.PauliZ(1), qml.PauliZ(0) @ qml.PauliZ(1), qml.PauliX(0) @ qml.PauliX(1)]
Ham = qml.Hamiltonian(coeffs, ops)
dev = qml.device("default.qubit", wires=2)

@qml.qnode(dev)
def energy(theta):
    qml.PauliX(wires=0)                      # Hartree-Fock state: qubit 0 = 1
    qml.RY(theta, wires=1); qml.CNOT(wires=[1, 0])   # cos(t/2)|q1=0,q0=1> + sin(t/2)|q1=1,q0=0>
    return qml.expval(Ham)

theta = np.array(0.0, requires_grad=True)
opt = qml.GradientDescentOptimizer(0.8)
print(f"Hartree-Fock energy {float(energy(theta)):.4f} Ha")
for _ in range(60):
    theta = opt.step(energy, theta)
exact = np.linalg.eigvalsh(qml.matrix(Ham, wire_order=[0, 1]))[0]
print(f"VQE energy {float(energy(theta)):.4f} Ha at theta = {float(np.degrees(theta)):.1f} deg; exact {float(exact):.4f} Ha")
