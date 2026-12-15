"""Concept threads: the same idea met three times, once per go, each time deeper."""
THREADS = [
    dict(id="scale", name="Exponential state space", icon="stack", sys="quantum", stops=[
        ("1.1", "n qubits need 2ⁿ amplitudes; memory doubles per qubit.", "How much memory do 30 qubits need?", "About 16 GiB."),
        ("2.1", "A simulator is an array of 2ⁿ numbers with gates applied along one axis.", "What does applying a one-qubit gate cost?", "About 2ⁿ operations."),
        ("3.1", "Useful circuits must exceed what classical simulation can reach.", "Roughly where does exact statevector simulation stop?", "Around 50 qubits.")]),
    dict(id="shots", name="Measurement and shots", icon="dice", sys="data", stops=[
        ("1.3", "One measurement gives one bit; averages need many shots.", "How does the error fall with shots N?", "As 1/√N."),
        ("2.4", "Gradients are differences of noisy averages; parameter shift keeps them unbiased.", "Why do tiny finite-difference steps fail?", "They divide shot noise by a small number."),
        ("3.8", "A study's feasibility is a shot budget.", "How many circuits does one parameter-shift gradient need per data point?", "2P + 1.")]),
    dict(id="interference", name="Interference and phase", icon="waves", sys="quantum", stops=[
        ("1.4", "H – phase – H turns a phase into a probability.", "What is P(0) for phase φ?", "cos²(φ/2)."),
        ("2.7", "QAOA phases bit strings by cost, then mixes so good ones interfere constructively.", "What does the mixer do?", "Rotates all qubits so phase differences become probability differences."),
        ("3.6", "Born machines shape a whole distribution by interference.", "How is a sample produced?", "By measuring the circuit once.")]),
    dict(id="entangle", name="Entanglement", icon="link", sys="circuit", stops=[
        ("1.5", "H and CNOT make a Bell state that beats the CHSH limit of 2.", "What score does a Bell state reach?", "2√2 ≈ 2.83."),
        ("2.8", "Too much entanglement and expressivity flatten the loss landscape.", "What is the flat region called?", "A barren plateau."),
        ("3.7", "Error-correcting codes use entanglement to hide a logical qubit from local errors.", "What do syndrome measurements reveal?", "Errors, not the stored data.")]),
    dict(id="loop", name="The hybrid learning loop", icon="loop", sys="learn", stops=[
        ("1.6", "A rotation angle is a weight; gradient descent tunes it.", "What rule gives exact gradients from the circuit?", "The parameter-shift rule."),
        ("2.3", "Encoding, trainable block and readout make a classifier.", "What must you report besides training accuracy?", "Held-out accuracy over several seeds, and a classical baseline."),
        ("3.4", "Reservoirs keep the circuit fixed and train only a linear readout.", "Why do reservoirs avoid barren plateaus?", "No circuit parameters are trained.")]),
    dict(id="encoding", name="Data encoding", icon="door", sys="data", stops=[
        ("1.7", "Data are prepared classically and enter the circuit as angles.", "Which tasks stay classical in a hybrid model?", "Pre-processing, loss, optimiser."),
        ("2.2", "Angle encoding makes the model a Fourier series; L encodings give frequencies up to L.", "What do trainable gates control?", "The Fourier coefficients."),
        ("3.2", "A model with few frequencies can be copied by a classical surrogate.", "How many frequencies must the surrogate match?", "All those of the quantum model, up to L.")]),
    dict(id="noise", name="Noise and its remedies", icon="warn", sys="noise", stops=[
        ("1.8", "Fidelity falls as (1 − p)^gates.", "About how many gates are useful at error p?", "About 1/p."),
        ("2.8", "Zero-noise extrapolation trades shots for less bias.", "Does mitigation cure barren plateaus?", "No."),
        ("3.7", "Below threshold, bigger codes suppress logical errors exponentially.", "How many physical qubits per logical qubit at distance d?", "About 2d².")]),
    dict(id="optim", name="Optimisation problems", icon="route", sys="apply", stops=[
        ("1.7", "A classical optimiser steers a quantum circuit under a budget of runs.", "What does SPSA save?", "Circuits per step: two, whatever the number of parameters."),
        ("2.7", "QAOA reaches 0.75 on a 4-node ring with one layer.", "What is the classical guarantee for MaxCut?", "0.878 (Goemans–Williamson)."),
        ("3.3", "Transport decisions become QUBOs with penalty terms.", "How many variables does an N × N assignment need?", "N².")]),
    dict(id="energy", name="Energies and ground states", icon="flask", sys="quantum", stops=[
        ("1.2", "⟨Z⟩ = cos θ is an average: the simplest expectation value.", "What is ⟨Z⟩ at the equator of the Bloch sphere?", "Zero."),
        ("2.6", "VQE lowers a measured energy, which can never fall below the ground state.", "What is chemical accuracy?", "About 1.6 mHa."),
        ("3.5", "Materials need 50–150 orbitals: about 2M qubits and error correction.", "Which algorithm gives guaranteed accuracy?", "Quantum phase estimation.")]),
    dict(id="honest", name="Honest evaluation", icon="scale", sys="apply", stops=[
        ("1.1", "Speed-ups are proven for some structured problems, not for everyday ML.", "What do you ask first of an advantage claim?", "Was the classical baseline tuned fairly?"),
        ("2.5", "Kernels have a proven advantage only on constructed data, and they concentrate.", "What happens to kernel values as qubits grow?", "They concentrate exponentially near a fixed value."),
        ("3.2", "Baseline, ablation and surrogate tests decide what you may claim.", "What does an ablation do?", "Replaces the quantum layer to see if it matters.")]),
]
