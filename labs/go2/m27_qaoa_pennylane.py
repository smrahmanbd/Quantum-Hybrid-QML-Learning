"""Module 2.7: one-layer QAOA for MaxCut on a ring of four nodes, in PennyLane (needs networkx)."""
import networkx as nx
import pennylane as qml
from pennylane import numpy as np
from pennylane import qaoa

graph = nx.cycle_graph(4)
cost_h, mixer_h = qaoa.maxcut(graph)             # cost_h's minimum corresponds to the maximum cut
dev = qml.device("default.qubit", wires=4)

@qml.qnode(dev)
def cost(params):
    for w in range(4): qml.Hadamard(wires=w)
    qaoa.cost_layer(params[0], cost_h); qaoa.mixer_layer(params[1], mixer_h)
    return qml.expval(cost_h)

params = np.array([0.5, 0.5], requires_grad=True)
opt = qml.AdamOptimizer(0.1)
for _ in range(80): params = opt.step(cost, params)
c = float(cost(params))
# PennyLane's MaxCut cost is sum over edges of (Z_i Z_j - 1)/2, so expected cut = -cost.
print(f"optimised angles {np.round(params, 3)}, expected cut {-c:.3f} of 4 (ratio {-c/4:.3f})")
