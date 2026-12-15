"""Module 2.2: One qubit, L encodings, frequencies up to L (the in-browser example from the module page; NumPy only).
A Fourier transform of the model output shows exactly the frequencies 0…L, whatever the random trainable angles are."""
import numpy as np
RX = lambda t: np.array([[np.cos(t/2), -1j*np.sin(t/2)], [-1j*np.sin(t/2), np.cos(t/2)]])
RY = lambda t: np.array([[np.cos(t/2), -np.sin(t/2)], [np.sin(t/2), np.cos(t/2)]])
rng = np.random.default_rng(3)
xs = np.linspace(-np.pi, np.pi, 64, endpoint=False)
for L in [1, 2, 3]:
    th = rng.uniform(0, 2*np.pi, (L + 1, 2))
    def f(x):
        psi = np.array([1, 0], complex)
        for l in range(L):
            psi = RX(x) @ RY(th[l, 0]) @ RX(th[l, 1]) @ psi     # trainable block, then encode x
        psi = RY(th[L, 0]) @ psi
        return abs(psi[0])**2 - abs(psi[1])**2
    spec = np.abs(np.fft.rfft([f(x) for x in xs])) / len(xs)
    print(f'L = {L}: frequencies present:', [k for k, a in enumerate(spec) if a > 1e-6])
