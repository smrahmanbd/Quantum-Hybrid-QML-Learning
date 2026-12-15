"""Module 2.3: the two-qubit variational classifier in PennyLane (needs: pip install pennylane).
Same task as the browser lab: is a point inside the circle x1^2 + x2^2 < 1.1?"""
import pennylane as qml
from pennylane import numpy as np

dev = qml.device("default.qubit", wires=2)

@qml.qnode(dev)
def circuit(x, theta):
    for layer in theta:
        qml.RX(2 * x[0], wires=0); qml.RX(2 * x[1], wires=1)        # data encoding (re-uploaded each layer)
        qml.RY(layer[0], wires=0); qml.RY(layer[1], wires=1)
        qml.CNOT(wires=[0, 1])
        qml.RY(layer[2], wires=0); qml.RY(layer[3], wires=1)
    return qml.expval(qml.PauliZ(0) @ qml.PauliZ(1))

rng = np.random.default_rng(1)
X = np.array(rng.uniform(-1.5, 1.5, (100, 2)), requires_grad=False)
y = np.array(np.where((X ** 2).sum(1) < 1.1, 1.0, -1.0), requires_grad=False)
Xtr, ytr, Xte, yte = X[:40], y[:40], X[40:], y[40:]

def cost(theta):
    return sum((circuit(x, theta) - t) ** 2 for x, t in zip(Xtr, ytr)) / len(Xtr)

theta = np.array(rng.uniform(-0.6, 0.6, (2, 4)), requires_grad=True)
opt = qml.AdamOptimizer(0.2)
for epoch in range(30):
    theta = opt.step(cost, theta)
acc = lambda A, t: float(np.mean([np.sign(circuit(x, theta)) == s for x, s in zip(A, t)]))
print(f"final loss {float(cost(theta)):.3f}, train accuracy {acc(Xtr, ytr):.2f}, test accuracy {acc(Xte, yte):.2f}")
