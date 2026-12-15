# Concept atlas: quantum computing and hybrid quantum machine learning

32 basic ideas, rules and equations used in quantum computing and hybrid quantum machine learning.
Generated from `content/concepts.py` by `build.py`; the interactive version with calculators is `concepts.html` on the course site.
Equations follow the sources listed on the web page. Worked examples use the numbers of the course labs.

## Contents

- **States and measurement**: Qubit and amplitudes, Born rule, Bloch sphere, State space of n qubits, Shots and standard error, Expectation value
- **Gates, circuits and resources**: Gates as rotations, Hadamard gate, Interference, CNOT and entanglement, CHSH inequality, Circuit depth and gate count
- **Learning with circuits**: Parameterised circuit (ansatz), Parameter-shift rule, Angle encoding and re-uploading, Quantum kernel, Shot budget of training, Generalisation in QML
- **Variational algorithms**: Variational principle, Hamiltonian as Pauli terms, QAOA layer, QUBO and penalties, Born machine
- **Noise, trainability and error correction**: Circuit fidelity, Barren plateau, Zero-noise extrapolation, Surface-code scaling, Classical simulability
- **Evidence and evaluation**: Quantum advantage, utility, supremacy, Baselines and ablation, Classical surrogate, Dequantization

## States and measurement

*Go 1, modules 1.1–1.3.* What a quantum computer stores and what it lets you read.

### Qubit and amplitudes

A qubit's state is a pair of complex numbers, the amplitudes of |0⟩ and |1⟩. They are not probabilities; their squared sizes are.

    |ψ⟩ = α|0⟩ + β|1⟩, |α|² + |β|² = 1

| Symbol | Meaning |
| --- | --- |
| α, β | complex amplitudes |
| |0⟩, |1⟩ | the two basis states |

**Worked example.** α = 0.6, β = 0.8: P(0) = 0.36, P(1) = 0.64.

**Intuition.** Like the two components of an arrow of length one.

**Where it appears in the course.** Module 1.2; the array in the simulator of module 2.1.

**Watch out.** Amplitudes can be negative or complex. That is what makes cancellation possible.

**Check yourself.** α = β = 1/√2. P(1) is…

a) 0.25
b) 0.5
c) 0.71
d) 1

*Answer: b. The square of 0.707 is 0.5.*

### Born rule

The probability of a measurement outcome is the squared magnitude of its amplitude. After measuring, the state is the outcome you read.

    P(z) = |⟨z|ψ⟩|²

| Symbol | Meaning |
| --- | --- |
| z | a bit string |
| ⟨z|ψ⟩ | the amplitude of z |

**Worked example.** State (|00⟩ + |11⟩)/√2: P(00) = P(11) = 0.5, P(01) = P(10) = 0.

**Intuition.** Nature gives samples, never the formula.

**Where it appears in the course.** Modules 1.2 and 1.3; every 'probs' call in the labs.

**Watch out.** You cannot read amplitudes directly, only estimate probabilities from many shots.

### Bloch sphere

Any one-qubit state is an arrow on a unit sphere, with tilt θ from the north pole and phase φ around the axis.

    |ψ⟩ = cos(θ/2)|0⟩ + e^iφ sin(θ/2)|1⟩

| Symbol | Meaning |
| --- | --- |
| θ | tilt: sets the probabilities |
| φ | phase: sets interference |

**Worked example.** θ = 60°: P(1) = sin²(30°) = 0.25; ⟨Z⟩ = cos 60° = 0.5.

**Intuition.** A globe: north is 0, south is 1, the equator is 50/50.

**Where it appears in the course.** Module 1.2 explorer.

**Watch out.** Half-angles: θ = 90° is an equal superposition, not θ = 45°.

### State space of n qubits

n qubits are described by 2ⁿ amplitudes, one per bit string. Each added qubit doubles the description.

    memory = 16 bytes × 2ⁿ

| Symbol | Meaning |
| --- | --- |
| n | number of qubits |

**Worked example.** 30 qubits: 16 GiB. 40 qubits: 16 TiB. 50 qubits: 16 PiB.

**Intuition.** Rice doubling on a chessboard.

**Where it appears in the course.** Modules 1.1 and 2.1.

**Watch out.** This is the cost of simulating, not a count of 'parallel computations' you can read out.

**Check yourself.** Memory for 31 qubits is…

a) 16 GiB
b) 17 GiB
c) 32 GiB
d) 160 GiB

*Answer: c. One more qubit doubles 16 GiB.*

### Shots and standard error

An average is estimated from repeated runs. Its typical error falls as one over the square root of the number of shots.

    SE = √(p(1 − p)/N)

| Symbol | Meaning |
| --- | --- |
| p | true probability |
| N | shots |

**Worked example.** p = 0.25, N = 1,875: SE = 0.01.

**Intuition.** Ten times the accuracy costs a hundred times the shots.

**Where it appears in the course.** Module 1.3; the budget in module 3.8.

**Watch out.** More shots reduce random error only; bias from hardware noise remains.

### Expectation value

The average of a measured quantity over many shots. For Z, outcome 0 counts +1 and outcome 1 counts −1.

    ⟨Z⟩ = P(0) − P(1)

| Symbol | Meaning |
| --- | --- |
| ⟨Z⟩ | a number between −1 and +1 |

**Worked example.** P(0) = 0.75: ⟨Z⟩ = 0.5.

**Intuition.** A batting average of the qubit.

**Where it appears in the course.** The output of every model in Go 2.

**Watch out.** An expectation value is not one reading; one reading is always ±1.

## Gates, circuits and resources

*Go 1, modules 1.4–1.5; Go 2, module 2.1.* How states are changed, and what makes the change quantum.

### Gates as rotations

A gate is a reversible operation that rotates the state. Rotation gates RX, RY, RZ turn the Bloch arrow by a chosen angle.

    RY(θ) = [[cos θ/2, −sin θ/2], [sin θ/2, cos θ/2]]

| Symbol | Meaning |
| --- | --- |
| θ | rotation angle; later a trainable weight |

**Worked example.** RY(θ) on |0⟩ gives ⟨Z⟩ = cos θ.

**Intuition.** Dials on the state.

**Where it appears in the course.** Module 1.4; qsim.py.

**Watch out.** Gates never read the state; only measurement does.

### Hadamard gate

H turns |0⟩ into an equal superposition and back again. Applied twice it does nothing.

    H|0⟩ = (|0⟩ + |1⟩)/√2, H|1⟩ = (|0⟩ − |1⟩)/√2

**Worked example.** H then H on |0⟩ returns |0⟩: the two paths to |1⟩ cancel.

**Intuition.** A beam splitter for qubits.

**Where it appears in the course.** Module 1.4.

**Watch out.** A superposition from H is not a random bit: a second H undoes it.

### Interference

Amplitudes reaching the same outcome by different paths add. With equal signs they reinforce; with opposite signs they cancel.

    H – RZ(φ) – H: P(0) = cos²(φ/2)

| Symbol | Meaning |
| --- | --- |
| φ | relative phase between the two paths |

**Worked example.** φ = 120°: P(0) = cos²(60°) = 0.25.

**Intuition.** Two water waves meeting.

**Where it appears in the course.** Module 1.4; QAOA in 2.7; Born machines in 3.6.

**Watch out.** Interference needs the paths to stay unobserved; noise acts like peeking.

**Check yourself.** At φ = 180° the chance of reading 0 is…

a) 1
b) 0.5
c) 0.25
d) 0

*Answer: d. The two contributions cancel.*

### CNOT and entanglement

CNOT flips a target qubit when the control is 1. Acting on a superposed control it creates entanglement: a joint state with no single-qubit description.

    CNOT · (H ⊗ I)|00⟩ = (|00⟩ + |11⟩)/√2

**Worked example.** Each qubit alone reads 0 or 1 at random; together they always agree.

**Intuition.** Two dice that always match, but with more besides.

**Where it appears in the course.** Module 1.5.

**Watch out.** Perfect correlation alone could be classical; entanglement shows in several measurement bases.

### CHSH inequality

A score built from four correlations. Any classical explanation gives at most 2; entangled qubits reach 2√2.

    S = E(a,b) + E(a,b′) + E(a′,b) − E(a′,b′) ≤ 2 (classical)

| Symbol | Meaning |
| --- | --- |
| E | correlation, between −1 and +1 |

**Worked example.** Bell state, angles 0°, 90°, ±45°: S = 2.83.

**Intuition.** A test no pre-agreed script can pass.

**Where it appears in the course.** Module 1.5 explorer.

### Circuit depth and gate count

Depth is the number of layers of gates that cannot be done at the same time. Two-qubit gate count and depth decide how much noise a circuit collects.

    gates ≈ n × depth / 2 (brickwork)

| Symbol | Meaning |
| --- | --- |
| n | qubits |

**Worked example.** 20 qubits × 20 layers: about 200 two-qubit gates.

**Intuition.** The length of the recipe.

**Where it appears in the course.** Modules 1.8 and 3.1.

**Watch out.** Compiling to a device's connectivity can multiply the depth.

## Learning with circuits

*Go 1, modules 1.6–1.7; Go 2, modules 2.2–2.5.* How a circuit becomes a model and how it is trained.

### Parameterised circuit (ansatz)

A circuit with tunable rotation angles. The angles play the role of weights; the choice of layout is called the ansatz.

    f(x; θ) = ⟨0|U†(x, θ) O U(x, θ)|0⟩

| Symbol | Meaning |
| --- | --- |
| x | input data |
| θ | trainable angles |
| O | observable measured |

**Worked example.** One qubit: f(θ) = cos θ.

**Intuition.** A machine with dials.

**Where it appears in the course.** Modules 1.6, 2.3.

**Watch out.** More parameters are not automatically better: see barren plateaus.

### Parameter-shift rule

The exact derivative of an expectation value with respect to a rotation angle equals half the difference of two runs with the angle shifted by ±90°.

    ∂f/∂θ = ½ [ f(θ + π/2) − f(θ − π/2) ]

**Worked example.** f = cos θ at θ = 60°: ½[cos 150° − cos(−30°)] = −0.866 = −sin 60°.

**Intuition.** Lean a quarter turn each way and compare.

**Where it appears in the course.** Modules 1.6 and 2.4.

**Watch out.** It costs two circuits per parameter. Backpropagation has no general hardware equivalent.

**Check yourself.** A model with 30 parameters needs how many circuits per gradient?

a) 30
b) 31
c) 60
d) 900

*Answer: c. Two per parameter.*

### Angle encoding and re-uploading

A feature becomes a rotation angle. Repeating the encoding L times lets the model express frequencies up to L.

    f(x) = Σ_k=−L…L c_k e^ikx

| Symbol | Meaning |
| --- | --- |
| L | number of encoding repetitions |
| c_k | coefficients set by the trainable gates |

**Worked example.** Target sin 3x needs L ≥ 3.

**Intuition.** Each reading of the data adds one harmonic.

**Where it appears in the course.** Module 2.2.

**Watch out.** Feature scaling changes the frequencies; it is part of the model.

### Quantum kernel

The squared overlap between two data-encoding states. It measures similarity and feeds a classical kernel machine.

    k(x, x′) = |⟨φ(x)|φ(x′)⟩|²

| Symbol | Meaning |
| --- | --- |
| φ(x) | the state encoding x |

**Worked example.** Product angle encoding: k = Π cos²((xᵢ − x′ᵢ)/2).

**Intuition.** Hold two patterns to the light and see how much passes.

**Where it appears in the course.** Module 2.5.

**Watch out.** Values concentrate towards a constant as qubits grow.

### Shot budget of training

The number of circuit runs in a parameter-shift training job.

    runs = (2P + 1) × batch × iterations × shots

| Symbol | Meaning |
| --- | --- |
| P | parameters |

**Worked example.** P = 20, batch 20, 100 iterations, 1,000 shots: 82 million runs, about 23 h at 1 ms.

**Intuition.** The till receipt of a hybrid experiment.

**Where it appears in the course.** Modules 1.7 and 3.8.

**Watch out.** Queue time, compilation and calibration are extra.

### Generalisation in QML

Theory bounds the gap between training and test error by roughly the square root of the number of trainable gates over the number of training points.

    gap ≲ √(T / N)

| Symbol | Meaning |
| --- | --- |
| T | trainable gates |
| N | training examples |

**Worked example.** T = 20, N = 500: gap of order 0.2 at worst.

**Intuition.** Few knobs, few examples needed.

**Where it appears in the course.** Module 3.8 (Caro et al., 2022).

**Watch out.** A good bound on generalisation says nothing about whether training succeeds.

## Variational algorithms

*Go 2, modules 2.6–2.7; Go 3, modules 3.3, 3.5, 3.6.* The hybrid loop applied to energies, optimisation and sampling.

### Variational principle

The energy measured on any trial state is never below the true ground-state energy.

    E(θ) = ⟨ψ(θ)|H|ψ(θ)⟩ ≥ E₀

| Symbol | Meaning |
| --- | --- |
| H | Hamiltonian |
| E₀ | ground-state energy |

**Worked example.** H₂ model: Hartree–Fock −1.8369 Ha, exact −1.8572 Ha.

**Intuition.** A glass floor under the marble.

**Where it appears in the course.** Module 2.6.

**Watch out.** Noise and shot error can push a measured value below E₀.

### Hamiltonian as Pauli terms

An energy operator is written as a weighted sum of products of Pauli operators; each is measured separately.

    H = Σ cᵢ Pᵢ

| Symbol | Meaning |
| --- | --- |
| Pᵢ | a product such as Z₀Z₁ or X₀X₁ |

**Worked example.** The two-qubit H₂ model has 5 terms; a molecule with M orbitals has about M⁴.

**Intuition.** Weighing a cargo one crate at a time.

**Where it appears in the course.** Modules 2.6 and 3.5.

**Watch out.** Measurement cost, not circuit depth, usually limits VQE.

### QAOA layer

A cost step that phases each bit string by its cost, followed by a mixer that rotates every qubit.

    |ψ⟩ = e^−iβΣX e^−iγC |+⟩^⊗n

| Symbol | Meaning |
| --- | --- |
| γ, β | angles tuned classically |
| C | cost function |

**Worked example.** Ring of 4 nodes, one layer: ratio 0.75.

**Intuition.** Mark, then stir.

**Where it appears in the course.** Module 2.7.

**Watch out.** Good small-instance results say nothing about scaling.

### QUBO and penalties

Binary decisions with a quadratic cost; constraints become penalty terms with weight A.

    E(x) = cost(x) + A × (violations)²

| Symbol | Meaning |
| --- | --- |
| A | penalty weight |

**Worked example.** 3 buses × 3 chargers: 9 variables; A ≥ 4 for a valid optimum.

**Intuition.** A ledger and a whistle.

**Where it appears in the course.** Module 3.3.

**Watch out.** N items in N slots need N² variables.

### Born machine

A circuit used as a generative model: each measurement is a sample with probability |amplitude|².

    p_θ(z) = |⟨z|U(θ)|0⟩|²

**Worked example.** 3 qubits model 8 scenarios; two layers reach KL = 0.004.

**Intuition.** A pinball table whose bumpers you tune.

**Where it appears in the course.** Module 3.6.

**Watch out.** You get samples, not probabilities; losses must work from samples.

## Noise, trainability and error correction

*Go 1, module 1.8; Go 2, module 2.8; Go 3, modules 3.1 and 3.7.* What stops circuits from growing, and what is being done about it.

### Circuit fidelity

The chance that no gate failed. It decays exponentially with the number of gates.

    F ≈ (1 − p)^G

| Symbol | Meaning |
| --- | --- |
| p | error per gate |
| G | number of gates |

**Worked example.** p = 0.1%, G = 1,000: F = 37%.

**Intuition.** A leaking pipe with a thousand joints.

**Where it appears in the course.** Modules 1.8 and 3.1.

**Watch out.** Useful size is about 1/p gates without error correction.

**Check yourself.** p = 0.5%, G = 200. F is about…

a) 99%
b) 90%
c) 37%
d) 1%

*Answer: c. pG = 1, and e⁻¹ ≈ 0.37.*

### Barren plateau

For deep, expressive circuits the variance of the gradient shrinks exponentially with the number of qubits.

    Var[∂L/∂θ] ~ 2^−n

| Symbol | Meaning |
| --- | --- |
| n | qubits |

**Worked example.** From 2 to 10 qubits the variance falls about 500-fold in the course explorer.

**Intuition.** A salt flat with no slope to follow.

**Where it appears in the course.** Module 2.8.

**Watch out.** Structure that avoids plateaus often makes the circuit classically simulable.

### Zero-noise extrapolation

Measure at deliberately amplified noise levels and extrapolate back to zero noise.

    ⟨O⟩(λ) ≈ ⟨O⟩₀ e^−cλ, extrapolate to λ = 0

| Symbol | Meaning |
| --- | --- |
| λ | noise scale factor |

**Worked example.** 0.61, 0.50, 0.36 at 1×, 2×, 3×: exponential fit gives about 0.81 (true 0.80).

**Intuition.** Rewind a fading photo.

**Where it appears in the course.** Module 2.8.

**Watch out.** Variance grows; overhead rises exponentially with circuit size.

### Surface-code scaling

Below a threshold error rate, each increase of the code distance by 2 multiplies the logical error by p/p_th.

    p_L ≈ 0.1 (p/p_th)^(d+1)/2, qubits ≈ 2d²

| Symbol | Meaning |
| --- | --- |
| d | code distance |
| p_th | threshold, about 1% |

**Worked example.** p = 0.1%, d = 21: p_L = 10⁻¹², 882 physical qubits per logical qubit.

**Intuition.** A stadium card display that survives sneezes.

**Where it appears in the course.** Module 3.7.

**Watch out.** A rule of thumb; real overhead includes T-gate factories and routing.

### Classical simulability

Whether a classical algorithm can reproduce a circuit's relevant outputs efficiently. Small, shallow, noisy or highly structured circuits usually can be.

**Worked example.** Statevector: up to about 50 qubits. Clifford circuits: thousands of qubits. Tensor networks: low-entanglement circuits.

**Intuition.** If a laptop can do it, it is not an advantage.

**Where it appears in the course.** Modules 2.8, 3.1, 3.2.

**Watch out.** 'Not simulable by brute force' is weaker than 'not simulable'.

## Evidence and evaluation

*Go 3, modules 3.1, 3.2, 3.8.* How to tell a quantum result from a result that happens to use a quantum circuit.

### Quantum advantage, utility, supremacy

Advantage: beating all known classical methods on a defined task. Utility: reliable results beyond brute-force simulation. The words are often used loosely.

**Worked example.** Factoring: proven speed-up. Random-circuit sampling: experimental advantage on an artificial task. Everyday ML: none shown.

**Intuition.** Faster on which road, against which car?

**Where it appears in the course.** Module 3.1.

**Watch out.** Always ask: which task, which classical competitor, at what scale?

### Baselines and ablation

A baseline is a tuned classical model on the same data; an ablation removes the quantum layer to see whether it mattered.

**Worked example.** Hybrid network 96%; same network with a 4-unit classical layer in place of the circuit 96%: no quantum contribution.

**Intuition.** Lift out the strange engine and see if the car still rolls.

**Where it appears in the course.** Module 3.2.

**Watch out.** Untuned baselines are the most common flaw in QML papers.

### Classical surrogate

A classical model fitted to a trained quantum model's outputs. If it matches, predictions no longer need quantum hardware.

    frequencies to fit: (2L + 1)^d

| Symbol | Meaning |
| --- | --- |
| L | encoding repetitions |
| d | features |

**Worked example.** L = 3, d = 1: 7 coefficients, recovered from 12 samples.

**Intuition.** A sketch good enough to drive away.

**Where it appears in the course.** Module 3.2.

**Watch out.** A surrogate addresses inference, not the cost of training.

### Dequantization

Finding a classical algorithm that matches a proposed quantum algorithm when given comparable access to the data.

**Worked example.** Tang (2019) matched the quantum recommendation-systems algorithm classically, up to polynomial factors.

**Intuition.** Someone finds an ordinary key for the special lock.

**Where it appears in the course.** Module 3.2.

**Watch out.** Dequantization removes exponential claims; polynomial gaps may remain.

