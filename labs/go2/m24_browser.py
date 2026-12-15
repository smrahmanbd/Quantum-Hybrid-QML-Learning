"""Module 2.4: Parameter shift versus finite difference with shots (the in-browser example from the module page; NumPy only).
Four thousand repeated experiments. Parameter shift is unbiased with a small error; finite differences are far noisier."""
import numpy as np
rng = np.random.default_rng(2)
theta, shots, trials = np.radians(60), 200, 4000
def f(t):                                # noisy estimate of <Z> = cos(t)
    return 1 - 2 * rng.binomial(shots, (1 - np.cos(t)) / 2, trials) / shots
exact = -np.sin(theta)
ps = (f(theta + np.pi/2) - f(theta - np.pi/2)) / 2
print(f'exact gradient {exact:.3f}')
print(f'parameter shift : mean {ps.mean():.3f}, rms error {np.sqrt(((ps-exact)**2).mean()):.3f}')
for eps in [0.02, 0.1, 0.5]:
    fd = (f(theta + eps) - f(theta - eps)) / (2*eps)
    print(f'finite diff {eps:4.2f}: mean {fd.mean():.3f}, rms error {np.sqrt(((fd-exact)**2).mean()):.3f}')
