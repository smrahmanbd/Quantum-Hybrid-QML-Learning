"""Module 2.5: a fidelity quantum kernel estimated with circuits, used by kernel ridge regression.
Needs PennyLane. (With scikit-learn you can pass K to sklearn.svm.SVC(kernel='precomputed') instead.)"""
import numpy as np
import pennylane as qml

n = 2
dev = qml.device("default.qubit", wires=n)

def feature_map(x):
    for i in range(n): qml.RX(2 * x[i], wires=i)          # encoding scale 2, as in the classifier

@qml.qnode(dev)
def overlap(x1, x2):
    feature_map(x1)
    qml.adjoint(feature_map)(x2)
    return qml.probs(wires=range(n))

kernel = lambda a, b: float(overlap(a, b)[0])            # probability of all zeros = |<phi(a)|phi(b)>|^2
rng = np.random.default_rng(4)
X = rng.uniform(-1.5, 1.5, (60, 2)); y = np.where((X ** 2).sum(1) < 1.1, 1.0, -1.0)
Xtr, ytr, Xte, yte = X[:30], y[:30], X[30:], y[30:]
K = np.array([[kernel(a, b) for b in Xtr] for a in Xtr])
alpha = np.linalg.solve(K + 1e-3 * np.eye(len(Xtr)), ytr)
Kte = np.array([[kernel(a, b) for b in Xtr] for a in Xte])
print(f"kernel matrix {K.shape}, circuits run: {len(Xtr)**2 + len(Xte)*len(Xtr)}")
print(f"test accuracy {np.mean(np.sign(Kte @ alpha) == yte):.2f}")
