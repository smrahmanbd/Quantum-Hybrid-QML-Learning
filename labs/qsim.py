"""qsim: the small exact statevector simulator used by every lab in this course (NumPy only).
Convention: qubit 0 is the least significant bit of the basis-state index."""
import numpy as np

H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.diag([1.0, -1.0]).astype(complex)
def RX(t): return np.array([[np.cos(t / 2), -1j * np.sin(t / 2)], [-1j * np.sin(t / 2), np.cos(t / 2)]])
def RY(t): return np.array([[np.cos(t / 2), -np.sin(t / 2)], [np.sin(t / 2), np.cos(t / 2)]], dtype=complex)
def RZ(t): return np.diag([np.exp(-1j * t / 2), np.exp(1j * t / 2)])

def zero(n):
    psi = np.zeros(2 ** n, dtype=complex); psi[0] = 1
    return psi

def gate(psi, U, q, n):
    """Apply the 2x2 matrix U to qubit q."""
    t = np.moveaxis(psi.reshape([2] * n), n - 1 - q, 0)
    return np.moveaxis(np.tensordot(U, t, axes=1), 0, n - 1 - q).reshape(-1)

def cnot(psi, c, t, n):
    idx = np.arange(2 ** n); on = (idx >> c) & 1 == 1
    out = psi.copy(); out[idx[on]] = psi[idx[on] ^ (1 << t)]
    return out

def cz(psi, a, b, n):
    idx = np.arange(2 ** n); both = ((idx >> a) & 1) & ((idx >> b) & 1)
    return np.where(both == 1, -psi, psi)

def probs(psi): return np.abs(psi) ** 2

def expval_z(psi, qubits, n):
    """<Z...Z> on the listed qubits."""
    idx = np.arange(2 ** n); sign = np.ones(2 ** n)
    for q in qubits: sign *= 1 - 2 * ((idx >> q) & 1)
    return float(np.dot(probs(psi), sign))

def sample(psi, shots, rng):
    return rng.choice(len(psi), size=shots, p=probs(psi) / probs(psi).sum())

if __name__ == "__main__":
    n = 3; psi = gate(zero(n), H, 0, n); psi = cnot(cnot(psi, 0, 1, n), 0, 2, n)
    print("GHZ amplitudes:", np.round(psi.real, 3))
    print("<Z0 Z1> =", round(expval_z(psi, [0, 1], n), 3), " <Z0> =", round(expval_z(psi, [0], n), 3))
