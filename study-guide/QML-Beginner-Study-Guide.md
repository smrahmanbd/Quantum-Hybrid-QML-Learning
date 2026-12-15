# Quantum computing and hybrid quantum machine learning from zero

A beginner study guide built from the three goes of the course. Read a module's summary, do its worked numbers, then test yourself with the questions.

## Go 1: Foundations

Understand what a quantum computer is and how a hybrid quantum model learns: qubits, measurement and shots, gates and interference, entanglement, trainable circuits, the hybrid loop, and the limits set by noise.

### 1.1 What quantum computing and hybrid QML are

A quantum computer computes with qubits that superpose, interfere and entangle. Hybrid quantum machine learning lets a classical computer train a small quantum circuit inside a learning loop.

**You can:** say what a quantum computer and a hybrid quantum model are, in one sentence each; explain why n qubits need 2ⁿ numbers to describe; name the three resources: superposition, interference, entanglement; state honestly what is proven and what is still hoped for.

**Remember**

- A qubit's state is a pair of amplitudes; n qubits need 2ⁿ of them.
- Superposition, interference and entanglement are the three resources.
- Hybrid algorithms pair a small quantum circuit with a classical optimiser.
- Speed-ups are proven for some structured problems, not yet for everyday machine learning.

**Words**

- **Qubit**: The unit of quantum information; its state is a blend of 0 and 1 described by two amplitudes.
- **Superposition**: A state that is a weighted blend of several basis states.
- **NISQ**: Noisy intermediate-scale quantum: today's devices, with tens to a few hundred imperfect qubits and no full error correction.
- **Hybrid quantum–classical algorithm**: A method where a classical optimiser trains the parameters of a quantum circuit.

**Test yourself**

1. What is a hybrid quantum–classical algorithm?
   - *Answer:* A classical optimiser repeatedly runs a parameterised quantum circuit, reads measured averages, and updates the parameters to lower a loss.
2. Why can a laptop not simulate 60 qubits exactly?
   - *Answer:* The state has 2⁶⁰ amplitudes, about 16 million GiB of memory; each added qubit doubles it.
3. Why is 'tries all answers at once' misleading?
   - *Answer:* Measurement returns a single random outcome; only interference that concentrates probability on good answers helps.
4. A paper claims a quantum model beats a neural network on a small dataset. What do you ask first?
   - *Answer:* Was the classical baseline tuned equally, on the same data and budget, and does the result hold at larger scale and with noise?

### 1.2 Qubits and superposition

A qubit's state is an arrow on a sphere. Its tilt sets the chance of reading 0 or 1; its phase is invisible to a direct reading but decides how the qubit interferes.

**You can:** write a qubit state with two amplitudes; compute measurement probabilities from amplitudes; read tilt and phase on the Bloch sphere; explain why phase matters although it does not change the chances directly.

**Remember**

- A qubit state is two amplitudes; chances are their squared sizes.
- On the Bloch sphere, tilt sets the chances and phase is the turn around the axis.
- P(1) = sin²(θ/2) and ⟨Z⟩ = cos θ.
- Phase is invisible to a direct reading but controls interference.

**Words**

- **Amplitude**: A complex number attached to a basis state; its squared size is a probability.
- **Born rule**: The probability of an outcome is the squared size of its amplitude.
- **Bloch sphere**: A picture of a one-qubit state as an arrow on a unit sphere.
- **Phase**: The angle of an amplitude; relative phases control interference.

**Test yourself**

1. State the Born rule.
   - *Answer:* The probability of an outcome equals the squared magnitude of its amplitude.
2. A qubit has θ = 120°. What is P(1)?
   - *Answer:* sin²(60°) = 0.75.
3. Why do |+⟩ and |−⟩ behave differently if their chances are equal?
   - *Answer:* They differ by a relative phase of 180°, and a later gate turns that phase into different outcomes.
4. What does ⟨Z⟩ mean?
   - *Answer:* The average of many measurements, counting outcome 0 as +1 and outcome 1 as −1; it equals cos θ.

### 1.3 Measurement and shots

A single measurement gives one bit. Probabilities and averages are estimated by repeating the circuit, and the error falls only as one over the square root of the number of shots.

**You can:** explain why one run of a circuit is not enough; estimate a probability from shot counts; use the 1/√shots law to plan the number of shots; connect shot noise to the cost of quantum machine learning.

**Remember**

- One measurement gives one bit and destroys the superposition.
- Probabilities are estimated from many shots.
- Error shrinks like 1/√shots: 10× accuracy costs 100× shots.
- Shot counts are the budget of every hybrid algorithm.

**Words**

- **Shot**: One execution of a circuit followed by measurement.
- **Collapse**: The change of a quantum state to the outcome that was measured.
- **Shot noise**: Statistical error from estimating averages with a finite number of shots.
- **Readout error**: A hardware error where the recorded bit differs from the qubit's actual outcome.

**Test yourself**

1. What is a shot?
   - *Answer:* One run of the circuit ending in a measurement that returns one bit per qubit.
2. With p = 0.5, how many shots give a standard error of 0.01?
   - *Answer:* N = p(1−p)/SE² = 0.25/0.0001 = 2,500.
3. Why is a gradient noisier than a prediction?
   - *Answer:* It is a difference of two measured averages, so both errors add while the signal may be small.
4. Why can we not just read the amplitudes?
   - *Answer:* Measurement returns only a basis outcome and collapses the state; amplitudes must be inferred statistically.

### 1.4 Gates, circuits and interference

Gates rotate qubit states; a circuit is a sequence of gates ending in measurement. Interference between computational paths, controlled by phase, is what a quantum algorithm exploits.

**You can:** describe what X, H, RY, RZ and CNOT do; trace a one-qubit circuit by hand; predict the output of the H – phase – H circuit; explain how observing the path destroys interference.

**Remember**

- Gates are reversible rotations of the state.
- H – phase – H gives P(0) = cos²(φ/2): phase becomes probability.
- Peeking at the path destroys interference.
- Algorithms spread, mark with phases, and recombine.

**Words**

- **Gate**: A reversible operation that transforms qubit states.
- **Hadamard gate**: The gate that maps |0⟩ to an equal superposition and back.
- **Interference**: Addition or cancellation of amplitudes that reach the same outcome by different paths.
- **Circuit**: A sequence of gates applied to qubits, usually ending in measurement.

**Test yourself**

1. What does the Hadamard gate do to |0⟩ and to |1⟩?
   - *Answer:* |0⟩ → (|0⟩ + |1⟩)/√2 and |1⟩ → (|0⟩ − |1⟩)/√2.
2. For H – RZ(φ) – H, at what phase is P(0) = 0.25?
   - *Answer:* cos²(φ/2) = 0.25 gives φ = 120° (or 240°).
3. Why does peeking destroy interference?
   - *Answer:* Measurement collapses the state onto one path, so there is nothing left to recombine.
4. Describe the common shape of quantum algorithms.
   - *Answer:* Create superposition, imprint problem-dependent phases, and interfere so that good answers gain probability.

### 1.5 Entanglement: more than the sum of its qubits

Entangled qubits share one joint state. Their measurement results are correlated more strongly than any pre-agreed plan allows, which the CHSH test makes measurable.

**You can:** build a Bell state with H and CNOT; explain why an entangled state has no one-qubit description; interpret the CHSH score and its classical limit of 2; say why entanglement is needed for quantum advantage but not sufficient.

**Remember**

- H followed by CNOT creates a Bell state.
- An entangled state cannot be written qubit by qubit.
- CHSH: classical limit 2, quantum maximum 2√2 ≈ 2.83.
- Entanglement is necessary for advantage but not sufficient.

**Words**

- **Entanglement**: A joint state of several qubits that cannot be written as a product of single-qubit states.
- **Bell state**: A maximally entangled two-qubit state such as (|00⟩ + |11⟩)/√2.
- **CNOT**: A two-qubit gate that flips the target qubit when the control qubit is 1.
- **CHSH inequality**: A bound (S ≤ 2) obeyed by all local classical models and violated by entangled states.

**Test yourself**

1. Write a Bell state and the circuit that makes it.
   - *Answer:* (|00⟩ + |11⟩)/√2, made by H on one qubit followed by a CNOT to the other.
2. Why is perfect agreement of two bits not proof of entanglement?
   - *Answer:* Two parties could share a classical random bit. The proof needs several measurement choices, as in CHSH.
3. What are the classical and quantum CHSH limits?
   - *Answer:* 2 and 2√2 ≈ 2.83.
4. Why is entanglement necessary but not sufficient for quantum advantage?
   - *Answer:* Unentangled states are simulated with 2n numbers; but some entangled families (Clifford circuits) are also efficiently simulable.

### 1.6 A circuit that learns

A parameterised quantum circuit is a model: rotation angles are its weights. Training lowers a loss by gradient descent, with gradients measured on the circuit by the parameter-shift rule.

**You can:** describe a model, a loss and gradient descent in plain words; explain how a rotation angle acts as a trainable weight; do one gradient-descent step on a one-qubit model by hand; state the parameter-shift rule.

**Remember**

- A parameterised circuit is a model whose weights are rotation angles.
- Training is gradient descent on a loss.
- The parameter-shift rule measures exact gradients with two shifted runs per parameter.
- Quantum gradients cost 2P circuits; backpropagation has no cheap quantum analogue yet.

**Words**

- **Parameterised quantum circuit**: A circuit containing gates with adjustable angles; also called an ansatz or variational circuit.
- **Loss function**: A number measuring how far a model's outputs are from the targets.
- **Gradient descent**: An optimisation method that repeatedly moves parameters against the gradient of the loss.
- **Parameter-shift rule**: A way to obtain exact gradients of circuit outputs by evaluating the circuit at shifted parameter values.

**Test yourself**

1. State the parameter-shift rule for a rotation gate.
   - *Answer:* The derivative of an expectation value equals half the difference of its values at θ + π/2 and θ − π/2.
2. At θ = 90° for ⟨Z⟩ = cos θ, what does the rule give?
   - *Answer:* ½[cos 180° − cos 0°] = −1, equal to −sin 90°.
3. Why is a too-large learning rate harmful?
   - *Answer:* Steps overshoot the minimum, so the loss oscillates or grows instead of settling.
4. Why is quantum gradient evaluation expensive compared with backpropagation?
   - *Answer:* Each parameter needs two extra circuits, each with many shots, whereas backpropagation gets all gradients in one backward pass.

### 1.7 The hybrid loop: who does what

In a hybrid algorithm the quantum processor estimates numbers from shots and a classical computer optimises. Accuracy is paid for in circuit runs, so budgets shape every design choice.

**You can:** draw the hybrid loop and label each part; count circuit runs for a training job; explain how shot noise disturbs training; list what stays classical in a hybrid model.

**Remember**

- The quantum processor only estimates numbers; everything else is classical.
- Runs per step = (2P + 1) × batch × shots.
- Shot noise makes gradients jitter; hardware noise adds bias.
- Budgets decide circuit size, data size and accuracy.

**Words**

- **Expectation value**: The average of a measured quantity over many shots.
- **SPSA**: Simultaneous perturbation stochastic approximation: an optimiser that estimates a gradient from two evaluations.
- **Ansatz**: The chosen structure of a parameterised circuit.
- **Hybrid quantum neural network**: A classical neural network containing a parameterised quantum circuit as one layer.

**Test yourself**

1. List three tasks that stay classical in a hybrid algorithm.
   - *Answer:* Data pre-processing, computing the loss, and running the optimiser (also any classical network layers).
2. P = 30, batch 10, 500 shots, 200 steps: total runs?
   - *Answer:* (61) × 10 × 500 × 200 = 61 million.
3. What does SPSA trade away to save circuits?
   - *Answer:* It uses a noisy two-evaluation gradient estimate, so it needs more iterations but far fewer circuits per iteration.
4. Why does hardware noise differ from shot noise?
   - *Answer:* Shot noise is random and averages out with more shots; hardware noise shifts the average itself.

### 1.8 Noise, NISQ and honest expectations

Every gate fails with a small probability, so the chance of an error-free run falls exponentially with circuit size. This sets what today's machines can do and why error correction is the long-term route.

**You can:** estimate the fidelity of a circuit from its gate count and error rate; explain decoherence, gate error and readout error; distinguish error mitigation from error correction; judge whether a proposed circuit is realistic on current hardware.

**Remember**

- Fidelity decays as (1 − p)^gates; useful circuits have about 1/p gates.
- Mitigation costs shots and does not scale; correction costs qubits and does.
- Today's devices are NISQ: shallow circuits only.
- Judge claims by size, hardware, baseline and scaling.

**Words**

- **Decoherence**: Loss of a qubit's quantum state through interaction with its environment.
- **Fidelity**: A measure of how close the actual state or operation is to the ideal one.
- **Error mitigation**: Techniques that estimate noiseless results from noisy runs using extra circuits and post-processing.
- **Quantum error correction**: Encoding logical qubits in many physical qubits so that errors can be detected and repaired during computation.

**Test yourself**

1. p = 0.2% per two-qubit gate. Roughly how many gates before fidelity falls to 37%?
   - *Answer:* About 1/p = 500 gates.
2. Why does error mitigation not scale to large circuits?
   - *Answer:* Its sampling overhead grows exponentially with the amount of noise to be removed, hence with circuit size.
3. What does 'below threshold' mean?
   - *Answer:* The physical error rate is low enough that enlarging the error-correcting code reduces the logical error rate.
4. A paper trains a 6-qubit model on a simulator and claims advantage. Name two concerns.
   - *Answer:* Six qubits are trivially simulable, and no hardware noise or scaling evidence is given; also check the classical baseline.

## Go 2: Build and Implement

Build the working parts of hybrid quantum machine learning step by step: a simulator, data encodings, a variational classifier, hardware-style gradients, quantum kernels, VQE, QAOA, and the tools for trainability and noise.

### 2.1 Build a statevector simulator

A quantum circuit simulator is a list of 2ⁿ complex numbers and a rule for applying small matrices to it. Writing one in 20 lines removes the mystery from everything that follows.

**You can:** store an n-qubit state as an array of 2ⁿ amplitudes; apply one- and two-qubit gates with reshaping; compute probabilities, samples and expectation values; check a simulator against known states.

**Remember**

- A simulator stores 2ⁿ amplitudes and applies small matrices along one axis.
- CNOT swaps amplitudes; probabilities are squared magnitudes.
- Test against Bell and GHZ states and check the norm.
- Memory, not speed, is the first limit: about 30 qubits on a laptop.

**Words**

- **Statevector**: The array of all 2ⁿ amplitudes of an n-qubit state.
- **GHZ state**: The entangled state (|00…0⟩ + |11…1⟩)/√2.
- **Tensor contraction**: Multiplying arrays along chosen axes; how a gate is applied to one qubit of a register.
- **Endianness**: The convention for which qubit corresponds to which bit position in a label.

**Test yourself**

1. What data structure holds an n-qubit state in a simulator?
   - *Answer:* An array of 2ⁿ complex amplitudes.
2. Why should you never build the full matrix of a gate on n qubits?
   - *Answer:* It has 4ⁿ entries; applying the 2 × 2 gate along one axis costs only 2ⁿ.
3. How much memory do 34 qubits need at 16 bytes per amplitude?
   - *Answer:* 16 × 2³⁴ bytes = 256 GiB.
4. Why do sampling and exact probabilities differ in usefulness?
   - *Answer:* Exact probabilities exist only in simulation; hardware gives samples, so algorithms must work with sampled estimates.

### 2.2 Data encoding and feature maps

How data enter the circuit decides what a quantum model can express. Angle encoding makes the model a Fourier series; repeating the encoding adds frequencies; amplitude encoding is compact but costly to prepare.

**You can:** encode a feature as a rotation angle; compare angle, basis and amplitude encoding; explain why a re-uploading model is a Fourier series; choose the number of encoding repetitions for a target function.

**Remember**

- The encoding is the most important design choice in a quantum model.
- Angle encoding makes the model a Fourier series; L encodings give frequencies up to L.
- Trainable gates set coefficients, not frequencies.
- Amplitude encoding is compact but usually expensive to prepare.

**Words**

- **Feature map**: The circuit that writes classical data into a quantum state.
- **Angle encoding**: Encoding a feature as the angle of a rotation gate.
- **Data re-uploading**: Repeating the data-encoding gates several times within the circuit.
- **Amplitude encoding**: Encoding a normalised vector in the amplitudes of a quantum state.

**Test yourself**

1. What is a feature map?
   - *Answer:* The part of the circuit that encodes classical data into a quantum state.
2. Why is a re-uploading model a Fourier series?
   - *Answer:* Each encoding rotation contributes e^{±ix/2} factors; products of L of them give frequencies up to L, with coefficients set by the other gates.
3. Your target has a period one fifth of the data range. What do you change?
   - *Answer:* Rescale the feature or use at least five encoding repetitions so frequency 5 is available.
4. Why can amplitude encoding cancel a claimed speed-up?
   - *Answer:* Loading N values generally needs about N operations or QRAM, so the loading step can cost as much as a classical algorithm.

### 2.3 A variational quantum classifier, step by step

Assemble a complete hybrid model: encode two features, apply trainable rotations and a CNOT, read ⟨Z⟩, and train with parameter-shift gradients. Then test it on unseen data and against a classical baseline.

**You can:** write the forward pass of a two-qubit classifier; train it with parameter-shift gradients and Adam; evaluate on held-out data; compare with a classical baseline of similar size.

**Remember**

- A variational classifier = encoding + trainable block + expectation value.
- Train with parameter-shift gradients and an optimiser such as Adam.
- Always report held-out accuracy over several seeds.
- On toy tasks a tuned classical baseline is typically as good.

**Words**

- **Variational quantum classifier**: A parameterised circuit trained to output a class label through an expectation value.
- **Observable**: The quantity measured at the end of a circuit, such as Z on one qubit.
- **Adam**: A gradient-based optimiser that adapts step sizes using running averages of gradients.
- **Held-out data**: Data not used in training, kept to estimate real performance.

**Test yourself**

1. Name the three parts of a variational classifier circuit.
   - *Answer:* Data encoding, a trainable (variational) block, and measurement of an observable.
2. 12 parameters, batch of 25, 500 shots: runs per gradient step?
   - *Answer:* (2 × 12 + 1) × 25 × 500 = 312,500.
3. Why report several random seeds?
   - *Answer:* Training outcomes depend on initial parameters; one lucky seed can misrepresent typical performance.
4. What does a classical baseline with similar accuracy tell you?
   - *Answer:* That the task does not need a quantum model; the quantum circuit is correct but not advantageous.

### 2.4 Gradients on quantum hardware

On hardware every expectation value is noisy. The parameter-shift rule gives unbiased gradients whose only error is shot noise; finite differences amplify it. SPSA trades circuits for iterations.

**You can:** derive the parameter-shift rule for a rotation gate; explain why small finite-difference steps fail under shot noise; estimate the shot cost of one gradient; choose between parameter shift, SPSA and simulator backpropagation.

**Remember**

- Outputs of rotation gates are sinusoids in the angle, which makes the shift rule exact.
- Finite differences amplify shot noise by 1/ε.
- Parameter shift costs 2P circuits; SPSA costs 2 per step.
- Backpropagation is available only in simulation.

**Words**

- **Finite difference**: Approximating a derivative from function values at two nearby points.
- **Adjoint differentiation**: A simulator-only method that computes all gradients with a cost similar to a few circuit runs.
- **Unbiased estimator**: An estimate whose average over many repetitions equals the true value.
- **Pauli operator**: One of the matrices X, Y, Z; they generate the standard rotation gates.

**Test yourself**

1. Why is the parameter-shift rule exact?
   - *Answer:* Because expectation values depend on a rotation angle as a single-frequency sinusoid, whose derivative is a shifted copy of itself.
2. ε = 0.05: how much larger is finite-difference noise than parameter-shift noise?
   - *Answer:* A factor 1/ε = 20.
3. When would you choose SPSA?
   - *Answer:* On hardware with many parameters, where 2P circuits per step are unaffordable and noisy steps are acceptable.
4. Why can backpropagation not simply be run on hardware?
   - *Answer:* It needs intermediate amplitudes, which cannot be read without destroying the state.

### 2.5 Quantum kernels and support vector machines

A quantum kernel is the overlap between two encoded states. Feed the kernel matrix to a classical support vector machine and no circuit parameters need training. The catch: kernel values concentrate as qubits grow.

**You can:** compute a fidelity kernel between two data points; train a kernel classifier on a quantum kernel matrix; explain exponential concentration and its shot cost; say when a quantum kernel could beat classical kernels.

**Remember**

- A quantum kernel is the overlap of two encoded states.
- Training is classical and convex; the quantum device fills in the kernel matrix.
- Cost grows as N²; kernel values concentrate exponentially with qubits.
- Advantage is proven for specially structured data, not shown for ordinary data.

**Words**

- **Kernel**: A function measuring similarity between two inputs; the basis of support vector machines.
- **Fidelity kernel**: The squared overlap of two data-encoding quantum states.
- **Exponential concentration**: The tendency of kernel values to cluster exponentially close to a fixed value as qubits increase.
- **Support vector machine**: A classical classifier that finds a maximum-margin boundary using a kernel.

**Test yourself**

1. How is a fidelity kernel measured on hardware?
   - *Answer:* Apply U(x), then the inverse U†(x′), and record the probability of the all-zeros outcome.
2. Why is kernel training free of barren plateaus?
   - *Answer:* The optimisation is a classical convex problem over kernel coefficients; no circuit parameters are trained.
3. Why does concentration make kernels unusable?
   - *Answer:* All entries become almost equal and tiny, so the shots needed to distinguish them grow exponentially.
4. Your 12-qubit kernel has mean value 3 × 10⁻⁴. Name two fixes.
   - *Answer:* Reduce the encoding scale (bandwidth), or use a projected/local kernel or a problem-tailored feature map.

### 2.6 VQE: finding ground states

The variational quantum eigensolver prepares a trial state, measures its energy term by term and lets a classical optimiser lower it. It is the template for hybrid algorithms in chemistry and materials.

**You can:** state the variational principle; write a Hamiltonian as a sum of Pauli terms; run VQE on a two-qubit hydrogen model; explain chemical accuracy and the measurement cost.

**Remember**

- The measured energy of any trial state is an upper bound on the ground-state energy.
- Hamiltonians are measured as sums of Pauli terms.
- VQE = ansatz + term-by-term measurement + classical minimiser.
- Shot cost and noise limit VQE; large molecules need fault-tolerant methods.

**Words**

- **Hamiltonian**: The operator whose expectation value is a system's energy.
- **Variational principle**: The energy of any trial state is at least the ground-state energy.
- **Pauli term**: A product of Pauli operators (I, X, Y, Z) on several qubits; Hamiltonians are sums of them.
- **Chemical accuracy**: An energy error of about 1.6 millihartree (1 kcal/mol), needed for reliable chemistry.

**Test yourself**

1. State the variational principle.
   - *Answer:* For any trial state the expected energy is greater than or equal to the true ground-state energy.
2. Why does the number of Pauli terms matter?
   - *Answer:* Each term (or group) needs its own measurement circuits and shots; molecules have of order M⁴ terms.
3. What is correlation energy?
   - *Answer:* The difference between the Hartree–Fock energy and the exact energy; here about 20 mHa.
4. Why is VQE not expected to solve large industrial molecules?
   - *Answer:* Shot requirements, noise and optimisation difficulty grow too fast; resource studies favour fault-tolerant phase estimation.

### 2.7 QAOA for optimisation

The quantum approximate optimisation algorithm alternates a cost step and a mixing step, with angles tuned by a classical optimiser. MaxCut on a small graph shows how it works and where its limits are.

**You can:** encode MaxCut as a cost function over bit strings; build one QAOA layer; tune γ and β and read the approximation ratio; state what is known about QAOA versus classical algorithms.

**Remember**

- QAOA alternates a cost phase and a mixer rotation, with two angles per layer.
- A classical optimiser tunes the angles to raise the expected cost.
- One layer reaches 0.75 on the 4-ring; the classical guarantee for MaxCut is 0.878.
- No proven advantage over classical optimisation exists yet.

**Words**

- **MaxCut**: The problem of splitting a graph's nodes into two sets to maximise the number of edges between them.
- **QAOA**: Quantum approximate optimisation algorithm: alternating cost and mixer layers with classically tuned angles.
- **Approximation ratio**: The value achieved divided by the optimal value.
- **Mixer**: The QAOA layer that moves amplitude between bit strings, usually RX on every qubit.

**Test yourself**

1. What are the two steps of a QAOA layer?
   - *Answer:* A cost step that phases each bit string by its cost (angle γ) and a mixer step that rotates all qubits (angle β).
2. A graph has 7 edges and a maximum cut of 6. Random guessing gives what ratio?
   - *Answer:* Expected cut 3.5, so 3.5/6 ≈ 0.58.
3. Why does small-instance success not show advantage?
   - *Answer:* Small instances are solved exactly by brute force; advantage is about scaling to sizes classical methods cannot handle.
4. What limits increasing the number of QAOA layers?
   - *Answer:* Deeper circuits accumulate more noise and the parameter landscape becomes harder to optimise.

### 2.8 Trainability: barren plateaus and error mitigation

Deep random circuits have flat loss landscapes: gradients vanish exponentially with qubits. Structure avoids the plateau but often allows classical simulation. Error mitigation recovers accuracy at a shot cost.

**You can:** measure gradient variance as a function of qubit number; name four causes of barren plateaus; apply zero-noise extrapolation to a noisy expectation value; explain the trainability versus simulability tension.

**Remember**

- Deep random circuits have gradients that vanish exponentially with qubits.
- Causes: expressivity, global losses, entanglement, noise.
- Structure restores gradients but often allows classical simulation.
- Error mitigation reduces bias at a shot cost; it does not cure plateaus.

**Words**

- **Barren plateau**: A loss landscape whose gradients are exponentially small in the number of qubits almost everywhere.
- **Hardware-efficient ansatz**: A circuit of native single-qubit rotations and entangling gates, chosen for hardware convenience rather than problem structure.
- **Zero-noise extrapolation**: An error-mitigation method that extrapolates measurements at amplified noise back to the zero-noise limit.
- **Warm start**: Initialising a variational circuit from a classically obtained good solution.

**Test yourself**

1. Define a barren plateau.
   - *Answer:* A region covering almost all parameter space where loss gradients are exponentially small in the number of qubits.
2. Name four causes of barren plateaus.
   - *Answer:* Circuit expressivity, global loss functions, excessive entanglement and hardware noise.
3. Why does avoiding plateaus raise the question of classical simulability?
   - *Answer:* Non-vanishing gradients indicate the loss depends on a polynomially small subspace, which classical algorithms can often track.
4. ZNE gives 0.71, 0.62, 0.54 at 1×, 2×, 3× noise. Estimate the zero-noise value linearly.
   - *Answer:* The slope is about −0.085 per unit; 0.71 + 0.085 ≈ 0.795.

## Go 3: Research Frontier

Judge and design research in hybrid quantum machine learning: where advantage could come from, honest benchmarking, optimisation for transport and energy, mobility data, energy materials, generative models, error correction, and study design.

### 3.1 State of the field: where advantage could come from

Useful quantum computation must be too large to simulate yet above the noise. This brief maps that window, the advantages that are proven, and the shift from NISQ heuristics to early error-corrected machines.

**You can:** place a proposed circuit on the simulability–noise map; distinguish proven, plausible and unsupported advantage claims; summarise hardware status in physical and logical qubits; identify which QML directions survive current evidence.

**Remember**

- Useful circuits sit between classical simulability and the noise wall.
- Proven advantages involve special structure or quantum data.
- On ordinary data, tuned classical baselines match or beat current QML.
- Error correction is now demonstrated; the question is what to run on early logical qubits.

**Words**

- **Quantum advantage**: Solving a well-defined task better, faster or cheaper than any known classical method.
- **Quantum utility**: Producing reliable results at a scale beyond brute-force classical simulation, without a proof of advantage.
- **Dequantization**: Finding a classical algorithm that matches a proposed quantum algorithm's performance.
- **Logical qubit**: An error-corrected qubit encoded in many physical qubits.

**Test yourself**

1. What are the two walls that bound useful quantum computation?
   - *Answer:* Classical simulability (too small or structured) and noise (too deep).
2. Why does the benchmark of Bowles et al. matter?
   - *Answer:* It tested many popular QML models on many datasets with tuned baselines and found classical models generally better, undermining small-scale advantage claims.
3. Why might quadratic speed-ups not be useful?
   - *Answer:* Error correction slows each logical operation so much that a quadratic gain is cancelled for realistic problem sizes.
4. Give one learning task where a quantum advantage is proven or demonstrated.
   - *Answer:* Classifying data built on the discrete logarithm (proven), or learning properties of quantum states with quantum memory (demonstrated).

### 3.2 Honest benchmarking and classical surrogates

A quantum model is evidence of advantage only if tuned classical methods cannot match it. This brief gives a benchmarking protocol and shows how trained quantum models can be replaced by classical surrogates.

**You can:** design a fair comparison between a quantum and a classical model; explain dequantization and classical surrogates; build a Fourier surrogate of a trained quantum model; write a limitations paragraph for a QML study.

**Remember**

- Claims need tuned baselines, an ablation and a surrogate test.
- Report seeds, sizes, shots and hardware details; publish code.
- A trained re-uploading model can often be copied by a classical Fourier model.
- Surviving dequantization attempts is what makes a result interesting.

**Words**

- **Baseline**: A reference model against which a new method is compared.
- **Ablation**: Removing or replacing a component to measure its contribution.
- **Classical surrogate**: A classical model that reproduces the input–output behaviour of a trained quantum model.
- **Random Fourier features**: A classical technique that approximates kernels, and many quantum models, with randomly sampled frequencies.

**Test yourself**

1. List three checks before claiming a quantum result.
   - *Answer:* Tuned classical baselines, ablation of the quantum layer, and a classical surrogate test.
2. What does a successful classical surrogate imply?
   - *Answer:* Predictions of the trained model can be made classically, so any advantage must lie in training, not inference.
3. Your model uses 3 features with L = 2. How many Fourier frequencies might a surrogate need?
   - *Answer:* (2 × 2 + 1)³ = 125.
4. Why are untuned baselines a serious flaw?
   - *Answer:* They understate classical performance, so the quantum model appears better than it is.

### 3.3 Quantum optimisation for transport and energy

Routing, charging schedules, signal timing and grid dispatch can be written as QUBO problems and sent to annealers or QAOA. This brief shows the formulation, its qubit cost, and what the evidence says.

**You can:** formulate an assignment problem as a QUBO with penalties; count binary variables for routing and scheduling problems; choose penalty weights and explain why they matter; assess quantum optimisation claims against classical solvers.

**Remember**

- Quantum optimisation needs the problem as a QUBO: binary variables, cost plus penalties.
- Assignment and routing need about N² qubits before hardware overhead.
- Penalty weights must be large enough for validity but not larger than needed.
- No advantage over classical solvers has been demonstrated for transport problems.

**Words**

- **QUBO**: Quadratic unconstrained binary optimisation: minimise a quadratic function of 0/1 variables.
- **Ising model**: An equivalent formulation with ±1 spins; the native form for annealers and QAOA.
- **Penalty method**: Enforcing constraints by adding a cost for violating them.
- **Quantum annealing**: An analogue quantum method that searches for low-energy states of an Ising model.

**Test yourself**

1. What is a QUBO?
   - *Answer:* Minimisation of a quadratic function of binary variables with no explicit constraints; constraints are added as penalties.
2. A TSP with 30 cities in the standard encoding needs how many binary variables?
   - *Answer:* 30² = 900.
3. Why are very large penalty weights harmful on quantum hardware?
   - *Answer:* They compress real cost differences into a tiny fraction of the energy range, demanding precision that noisy or analogue devices lack.
4. What would count as real progress in quantum optimisation for transport?
   - *Answer:* Matching or beating strong classical solvers on realistic instances at scale, or a provable speed-up for a relevant problem class.

### 3.4 Hybrid QML for traffic and mobility data

Traffic forecasting, incident detection and demand prediction are popular QML test beds. This brief covers hybrid networks and quantum reservoirs for time series, and how to evaluate them against simple baselines.

**You can:** describe a hybrid quantum–classical network for time series; build a quantum reservoir computer for one-step forecasting; split time-series data without leakage; evaluate against persistence and linear baselines.

**Remember**

- Hybrid networks train a circuit end to end; reservoirs train only a linear readout.
- Reservoirs avoid quantum gradients and barren plateaus.
- On the toy series the reservoir is comparable to a linear model, not superior.
- Split by time, use baselines, report seeds and shot counts.

**Words**

- **Quantum reservoir computing**: Using a fixed quantum system to transform inputs into features, with only a classical readout trained.
- **Persistence forecast**: Predicting that the next value equals the current one; the simplest baseline.
- **Data leakage**: Information from the test period reaching the model during training.
- **Ridge regression**: Linear least squares with a small penalty on the weights.

**Test yourself**

1. What distinguishes a quantum reservoir from a variational circuit?
   - *Answer:* The reservoir circuit is fixed; only a classical linear readout is trained.
2. Why do reservoirs avoid barren plateaus?
   - *Answer:* No circuit parameters are optimised, so no quantum gradients are needed; training is linear least squares.
3. A reservoir reads 8 features with 1,000 shots each for 5,000 time steps. Total shots?
   - *Answer:* 8 × 1,000 × 5,000 = 40 million (fewer if features are measured in the same runs).
4. Why is persistence a necessary baseline?
   - *Answer:* Traffic changes slowly, so 'same as now' is already good; a model must beat it to add value.

### 3.5 Quantum simulation for energy and materials

Simulating electrons has the firmest case for quantum advantage. Battery materials, catalysts and carbon capture need accuracy beyond classical reach; resource estimates show what fault-tolerant machines must deliver.

**You can:** explain why electronic structure is hard classically; count qubits for a molecule with M orbitals; contrast VQE with quantum phase estimation; read a fault-tolerant resource estimate.

**Remember**

- Electronic structure is the application with the firmest case for quantum advantage.
- M orbitals need about 2M qubits; exact classical cost grows exponentially.
- Reliable answers need phase estimation on error-corrected machines.
- Realistic hybrid: quantum computers supply data, classical ML generalises it.

**Words**

- **Electronic structure problem**: Finding the energies and states of electrons in a molecule or material.
- **Active space**: The subset of orbitals and electrons treated with high accuracy.
- **Quantum phase estimation**: A fault-tolerant algorithm that reads out an energy as a phase with rigorous accuracy.
- **Strong correlation**: A regime where many electron configurations contribute and mean-field methods fail.

**Test yourself**

1. How many qubits does an M-orbital problem need?
   - *Answer:* About 2M (one per spin orbital), plus ancillas for the algorithm.
2. Why is electronic structure the firmest candidate for advantage?
   - *Answer:* The problem is itself quantum, exact classical cost is exponential, and quantum algorithms with polynomial cost and guarantees are known.
3. Why is VQE not the route to FeMoco?
   - *Answer:* Its number of measurements and its optimisation scale too badly; phase estimation on error-corrected hardware is needed.
4. What is a realistic hybrid role for ML here?
   - *Answer:* Train classical ML potentials or surrogates on high-accuracy energies supplied by quantum computation for the hardest configurations.

### 3.6 Quantum generative models and scenario sampling

A circuit is a natural sampler: measure it and bit strings appear with Born-rule probabilities. Born machines and classically trained, quantum-deployed models target the area where advantages are best founded.

**You can:** explain how a Born machine represents a distribution; train a small Born machine on a target distribution; state why sampling is a strong candidate for advantage; describe the 'train classically, sample quantumly' idea.

**Remember**

- A Born machine generates samples by measurement; probabilities are squared amplitudes.
- Sampling is where quantum hardness is best founded.
- Training with sample-based losses can suffer barren plateaus.
- Training classically and sampling quantumly is a promising, scalable design.

**Words**

- **Generative model**: A model that learns a distribution and produces new samples from it.
- **Born machine**: A quantum circuit used as a generative model via the Born rule.
- **Maximum mean discrepancy**: A distance between distributions computed from samples using a kernel.
- **KL divergence**: A measure of how one probability distribution differs from another.

**Test yourself**

1. How does a Born machine define probabilities?
   - *Answer:* The probability of bit string z is the squared magnitude of its amplitude in the circuit's output state.
2. Why is sampling a promising route to advantage?
   - *Answer:* Certain circuit output distributions are believed classically hard to sample, a claim with stronger theoretical backing than classification advantages.
3. What problem does classical training with quantum deployment solve?
   - *Answer:* It avoids barren plateaus and hardware gradient costs by training with classically computable losses, using hardware only for sampling.
4. Name a transport use for a generative model.
   - *Answer:* Sampling demand or travel-time scenarios, or synthetic trip records, for planning under uncertainty.

### 3.7 Error correction and the fault-tolerant roadmap

Error correction turns many noisy physical qubits into a few reliable logical ones. Below a threshold, larger codes suppress errors exponentially. This brief covers surface-code arithmetic and what it means for QML.

**You can:** explain how redundancy and syndrome measurement protect a logical qubit; estimate logical error rate and qubit overhead for a surface code; interpret 'below threshold' experiments; say which QML ideas change with fault tolerance.

**Remember**

- Error correction encodes one logical qubit in about 2d² physical qubits (surface code).
- Below threshold, logical error falls exponentially with distance.
- Exponential suppression was demonstrated in 2024; tens of logical qubits now exist.
- Fault tolerance shifts QML from shallow heuristics to algorithms with proven gains.

**Words**

- **Surface code**: A quantum error-correcting code on a 2D grid of qubits with local parity checks.
- **Code distance**: The minimum number of physical errors needed to cause an undetected logical error.
- **Syndrome**: The pattern of parity-check outcomes used to infer errors.
- **qLDPC code**: Quantum low-density parity-check code: a family with higher encoding rates than the surface code.

**Test yourself**

1. How many physical qubits per logical qubit does a distance-d surface code need?
   - *Answer:* About 2d² (d² data qubits and d² − 1 measure qubits).
2. p = 0.1%, threshold 1%. By what factor does the logical error drop when d increases by 2?
   - *Answer:* A factor p/p_th = 10.
3. How can errors be detected without measuring the data?
   - *Answer:* Parity checks measure joint properties of several qubits, revealing error locations but not the encoded state.
4. Why do variational heuristics lose their rationale with fault tolerance?
   - *Answer:* They were designed to fit shallow noisy circuits; when depth is available, algorithms with guarantees become preferable.

### 3.8 Designing and reporting a hybrid QML study

Bring it together: a research question with a reason for quantum structure, a shot budget, baselines, simulators and hardware runs, and a results section that states limits plainly.

**You can:** write a QML research question that is testable; budget shots and machine time before starting; plan simulator, noisy-simulator and hardware stages; report results with baselines, uncertainty and limitations.

**Remember**

- Ask a question that can fail, with a reason to expect quantum structure to help.
- Budget shots and machine time before anything else.
- Stage experiments: exact, shot noise, device noise, hardware.
- Report sizes, seeds, baselines, ablations and limitations; release code.

**Words**

- **Noise model**: A simulated description of device errors used to predict hardware behaviour.
- **Readout mitigation**: Correcting measured distributions for known readout errors.
- **Reproducibility**: The ability of others to obtain the same results from the reported methods, code and data.
- **Falsifiable question**: A question framed so that a possible outcome would count against the hypothesis.

**Test yourself**

1. Name the four experimental stages.
   - *Answer:* Exact simulation, simulation with shot noise, simulation with a device noise model, and hardware runs.
2. 40 parameters, batch 16, 150 iterations, 1,000 shots at 1 ms: machine hours?
   - *Answer:* (81 × 16 × 150 × 1,000) ms = 194 million ms ≈ 54 hours.
3. Why is a negative result valuable?
   - *Answer:* It tells the community which approaches do not help under fair comparison, saving effort and sharpening questions.
4. What makes a QML research question strong?
   - *Answer:* It specifies the regime, the structure the quantum model should exploit, the matched comparison, and what outcome would refute it.

