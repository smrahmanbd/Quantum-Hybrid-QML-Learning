"""Module 3.8: Budget a study before you start (the in-browser example from the module page; NumPy only).
Parameter-shift training of a 60-parameter model is weeks of machine time; SPSA or classical pre-training changes the picture."""
def budget(params, batch, iters, shots, ms_per_shot):
    circuits = (2*params + 1) * batch * iters
    total = circuits * shots
    return circuits, total, total * ms_per_shot / 3.6e6
for name, ms in [('superconducting, ~1 ms/shot', 1), ('trapped ion or atom, ~200 ms/shot', 200)]:
    c, s, h = budget(60, 32, 200, 2000, ms)
    print(f'{name:34s}: {c:,} circuits, {s:.2e} shots, {h:,.0f} hours')
c, s, h = budget(60, 32, 200, 2000, 1); print(f'with SPSA (2 circuits per step)   : {2*32*200:,} circuits, {2*32*200*2000*1/3.6e6:.1f} hours at 1 ms/shot')
