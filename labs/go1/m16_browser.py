"""Module 1.6: Gradient descent with the parameter-shift rule (the in-browser example from the module page; NumPy only).
The angle walks to 120°, where the output is −0.5."""
import numpy as np
f = lambda th: np.cos(th)                 # <Z> after RY(th)
target, th, lr = -0.5, 0.4, 0.3
for step in range(31):
    out = f(th)
    if step % 6 == 0:
        print(f'step {step:2d}: theta = {np.degrees(th):6.1f} deg, output = {out:+.3f}, loss = {(out-target)**2:.4f}')
    slope = (f(th + np.pi/2) - f(th - np.pi/2)) / 2      # parameter shift
    th -= lr * 2 * (out - target) * slope
