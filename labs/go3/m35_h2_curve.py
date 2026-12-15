"""Module 3.5: ground-state energy of H2 across bond lengths with PennyLane's quantum chemistry module.
Needs: pip install pennylane  (the built-in Hartree-Fock solver is used; no external chemistry package)."""
import numpy as np
import pennylane as qml

symbols = ["H", "H"]
print("bond (bohr)   Hartree-Fock (Ha)   exact in this basis (Ha)   correlation (mHa)")
for r in [1.0, 1.2, 1.4, 1.6, 2.0, 2.6]:
    coords = np.array([[0.0, 0.0, -r / 2], [0.0, 0.0, r / 2]])
    mol = qml.qchem.Molecule(symbols, coords)
    Hq, n_qubits = qml.qchem.molecular_hamiltonian(mol)
    Hm = qml.matrix(Hq, wire_order=range(n_qubits))
    hf = qml.qchem.hf_state(2, n_qubits).astype(float)
    psi = np.zeros(2 ** n_qubits); psi[int("".join(str(int(b)) for b in hf), 2)] = 1
    e_hf = float(np.real(psi @ Hm @ psi)); e0 = float(np.linalg.eigvalsh(Hm)[0])
    print(f"{r:10.2f}   {e_hf:16.4f}   {e0:22.4f}   {1000*(e_hf-e0):14.1f}")
print(f"qubits used: {n_qubits} (4 spin orbitals in the minimal STO-3G basis)")
