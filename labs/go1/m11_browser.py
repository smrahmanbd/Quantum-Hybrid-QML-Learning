"""Module 1.1: How fast does the state grow? (the in-browser example from the module page; NumPy only).
Each extra qubit doubles the memory. Change the list to find where your own computer gives up."""
for n in [10, 20, 30, 40, 50]:
    amplitudes = 2**n
    gib = 16 * amplitudes / 2**30      # 16 bytes per complex number
    print(f'{n} qubits: {amplitudes:.2e} amplitudes, {gib:,.3g} GiB')
