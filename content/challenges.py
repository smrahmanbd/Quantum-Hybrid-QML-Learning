"""Simulation challenges per module (rendered by assets/js/challenges.js; models call the shared cores in core.js).
Every challenge has a 'solution' checked by content/check_challenges.js. All numbers are teaching toys."""


def S(id, label, mn, mx, val, step=1, unit="", digits=0, hint=None):
    d = dict(id=id, label=label, min=mn, max=mx, value=val, step=step, unit=unit, digits=digits)
    if hint: d["hint"] = hint
    return d


def TG(id, label, val=False): return dict(id=id, label=label, type="toggle", value=val)
def P(q, options, answer): return dict(q=q, options=options, answer=answer)


def C(title, level, icon, model, metric, label, controls, op, target, goal, hint, explain, solution, predict=None, fixed=None, digits=2, view="line", unit="", **kw):
    d = dict(title=title, level=level, icon=icon, model=model, metric=metric, metricLabel=label, unit=unit, digits=digits, view=view, fixed=fixed or {}, controls=controls,
             op=op, target=target, goal=goal, hint=hint, explain=explain, solution=solution)
    if predict: d["predict"] = predict
    d.update(kw); return d


CH = {}
CH["1.1"] = [C("The laptop limit", "Warm-up", "cpu", "scale", "gib", "Memory needed (GiB)", [S("n", "Qubits", 1, 60, 10)], "=", 16, "Find the number of qubits whose exact description needs <b>16 GiB</b>.",
    "Every extra qubit doubles the memory; 20 qubits need about 16 MiB.", "2³⁰ amplitudes × 16 bytes = 16 GiB. Ten more qubits would need 16 TiB.", dict(n=30), P("Adding one qubit multiplies the memory by…", ["1.1", "2", "10"], 1), tol=0.01)]
CH["1.2"] = [C("One in four", "Warm-up", "compass", "qubit", "p1", "Chance of reading 1 (%)", [S("theta", "Tilt θ", 0, 180, 0, 1, "°"), S("phi", "Phase φ", 0, 360, 0, 5, "°")], "=", 25, "Set the qubit so that it reads 1 exactly <b>25%</b> of the time.",
    "P(1) = sin²(θ/2). Phase does not matter here.", "sin²(30°) = 0.25, so θ = 60°. Any phase works.", dict(theta=60, phi=0), P("Does the phase φ change this chance?", ["Yes", "No"], 1), tol=0.6, view="bars", digits=1)]
CH["1.3"] = [C("One percent", "Core", "dice", "shots", "se", "Typical error of the estimate", [S("shots", "Shots", 10, 5000, 100, 10)], "<=", 0.01, "With θ = 60° (true chance 0.25), find the <b>fewest shots</b> that bring the typical error to 0.01 or less.",
    "SE = √(p(1−p)/N). Solve for N.", "N = 0.25 × 0.75 / 0.01² = 1,875 shots; the slider step makes it 1,880.", dict(shots=1880), P("To halve the error you need…", ["2× shots", "4× shots", "8× shots"], 1), fixed=dict(theta=60), digits=4)]
CH["1.4"] = [C("Tune the fringe", "Core", "waves", "interfere", "p0", "Chance of reading 0 (%)", [S("phi", "Phase shift φ", 0, 360, 0, 5, "°")], "=", 25, "In the H – phase – H circuit, choose a phase that gives 0 exactly <b>25%</b> of the time.",
    "P(0) = cos²(φ/2).", "cos²(60°) = 0.25, so φ = 120° (or 240°).", dict(phi=120), P("At φ = 180°, the chance of reading 0 is…", ["100%", "50%", "0%"], 2), tol=0.6, digits=1)]
CH["1.5"] = [C("Beat the classical limit", "Core", "link", "bell", "S", "CHSH score", [S("b", "Bob's angle", 0, 90, 0, 1, "°"), TG("entangled", "Entangle the qubits", False)], ">=", 2.8, "Reach a CHSH score of <b>2.8</b> or more. No classical strategy can exceed 2.",
    "You need entanglement, and the right angle.", "With the Bell state, S = 2 cos b + 2 sin b, maximal (2.83) at 45°. Without entanglement S never exceeds 2.", dict(b=45, entangled=True), P("Can unentangled qubits score above 2?", ["Yes", "No"], 1))]
CH["1.6"] = [C("Learn in ten steps", "Core", "sliders", "train1", "loss", "Final loss", [S("lr", "Learning rate", 0.02, 2.5, 0.05, 0.02, digits=2)], "<=", 0.001, "The model gets only <b>10 training steps</b>. Choose a learning rate that brings the loss to 0.001 or less.",
    "Too small crawls, too large overshoots. Try values near 1.", "A learning rate around 0.6 to 1 converges in a handful of steps; above about 2 it overshoots.", dict(lr=0.8), P("A very large learning rate usually…", ["Converges fastest", "Overshoots", "Does nothing"], 1), fixed=dict(steps=10, target=-0.5), digits=4)]
CH["1.7"] = [C("Train on a budget", "Challenge", "coin", "train1", "loss", "Final loss", [S("shots", "Shots per circuit", 5, 500, 5, 5), S("steps", "Training steps", 5, 60, 10)], "<=", 0.002, "Reach a loss of 0.002 or less. Each step costs 3 circuits × shots; try to stay under <b>20,000 runs</b>.",
    "About 200 shots and 30 steps is 18,000 runs.", "Enough shots to steady the gradient, enough steps to converge: accuracy is bought with circuit runs.", dict(shots=200, steps=30), fixed=dict(lr=0.3, seed=5), digits=4)]
CH["1.8"] = [C("How deep can you go?", "Core", "warn", "frontier", "fid", "Error-free runs (%)", [S("depth", "Depth (layers)", 1, 200, 100)], ">=", 10, "A 20-qubit circuit on hardware with 0.5% two-qubit error. Find the <b>greatest depth</b> that still leaves 10% of runs error-free.",
    "Gates = qubits × depth / 2. Fidelity = 0.995^gates.", "0.995^G = 0.1 at G ≈ 459 gates, that is depth 45 for 20 qubits.", dict(depth=45), P("Fidelity falls with the number of gates…", ["Linearly", "Exponentially"], 1), fixed=dict(n=20, p=0.5), digits=1)]
CH["2.1"] = [C("Build a Bell state", "Warm-up", "link", "circuit", "bell", "Bell-state score", [S("g1", "Gate 1: 0 none, 1 H₀, 2 X₀, 3 RY₀", 0, 3, 0), S("g2", "Gate 2: 0 none, 1 H₁, 2 X₁, 3 CNOT", 0, 3, 0), S("g3", "Gate 3: 0 none, 1 CNOT, 2 CZ, 3 X₁", 0, 3, 0)], ">=", 0.99, "Choose gates that turn |00⟩ into the Bell state: outcomes 00 and 11, each 50%.",
    "Superpose one qubit, then link the other to it.", "H on qubit 0, then CNOT from 0 to 1.", dict(g1=1, g2=3, g3=0), view="bars")]
CH["2.2"] = [C("Enough frequencies", "Core", "waves", "fourier", "err", "Fit error", [S("L", "Encoding repetitions L", 1, 12, 1)], "<=", 0.02, "The target mixes sin x and sin 3x. Find the <b>smallest L</b> whose model can fit it.",
    "The model can express frequencies up to L.", "The target contains frequency 3, so L = 3 is the first model that can represent it.", dict(L=3), P("Can more training fix a model with L = 2?", ["Yes", "No"], 1), fixed=dict(target="two"), digits=3)]
CH["2.3"] = [C("Bend the boundary", "Core", "target", "vqc", "acc", "Test accuracy (%)", [S("layers", "Layers", 1, 4, 1), S("epochs", "Epochs", 5, 60, 10, 5)], ">=", 97, "Train the classifier to at least <b>97%</b> test accuracy with as few circuit evaluations as you can.",
    "One layer cannot make a ring-shaped boundary.", "Two layers and about 40 epochs separate inside from outside the circle.", dict(layers=2, epochs=40), digits=0)]
CH["2.4"] = [C("Best finite difference", "Core", "ruler", "pshift", "errFD", "Finite-difference error", [S("eps", "Step ε", 0.01, 1.5, 0.05, 0.01, digits=2)], "<=", 0.09, "With 200 shots, find a step ε that brings the finite-difference error to <b>0.09</b> or less. (Parameter shift achieves 0.025.)",
    "Tiny steps amplify noise; huge steps are biased.", "Around ε = 0.5 noise and bias balance; even there it is more than three times worse than parameter shift.", dict(eps=0.5), P("Making ε tiny makes the noise…", ["Smaller", "Larger"], 1), fixed=dict(shots=200, theta=60), digits=3)]
CH["2.5"] = [C("Rescue the kernel", "Challenge", "grid", "qkernel", "mean", "Typical kernel value", [S("scale", "Encoding scale", 0.1, 1.5, 1, 0.05, digits=2)], ">=", 0.1, "With 16 qubits the kernel has collapsed to about 10⁻⁵. Change the <b>encoding scale</b> until typical values are 0.1 or more.",
    "A smaller scale makes encoded states more alike.", "Scaling the features down (a narrower 'bandwidth') counters concentration; about 0.3 works here.", dict(scale=0.3), fixed=dict(n=16), digits=3)]
CH["2.6"] = [C("Chemical accuracy", "Core", "flask", "vqe", "err", "Above the ground state (mHa)", [S("theta", "Parameter θ", -90, 90, 0, 1, "°")], "<=", 1.6, "Starting from Hartree–Fock (θ = 0, 20 mHa too high), find an angle within <b>chemical accuracy</b> (1.6 mHa).",
    "The minimum is at a small negative angle.", "θ ≈ −13° recovers the correlation energy; the energy curve is a shifted cosine.", dict(theta=-13), P("Can the measured energy go below the true ground state (without noise)?", ["Yes", "No"], 1), digits=1)]
CH["2.7"] = [C("Three quarters", "Core", "split", "qaoa", "ratio", "Expected cut ÷ best cut", [S("gamma", "Cost angle γ", 0, 3.14, 0.1, 0.05, digits=2), S("beta", "Mixer angle β", 0, 1.57, 0.1, 0.05, digits=2)], ">=", 0.74, "On the 4-node ring, tune one QAOA layer to an expected ratio of <b>0.74</b> or more. Random guessing gives 0.5.",
    "Try γ near 0.8 and β near 0.4.", "The best single-layer ratio on this ring is 0.75; deeper circuits can do better.", dict(gamma=0.8, beta=0.4), fixed=dict(graph="ring4"), view="bars", digits=3)]
CH["2.8"] = [C("Keep the gradient alive", "Challenge", "warn", "plateau", "log10v", "log₁₀ of gradient variance", [S("n", "Qubits", 2, 10, 10), TG("local", "Measure one qubit only (local loss)", False), TG("shallow", "Use a shallow circuit (2 layers)", False)], ">=", -1, "At <b>10 qubits</b> the default gradient variance is about 10⁻³·⁵. Change the design, not the size, to keep it above 10⁻¹.",
    "A local loss helps; local and shallow together help most.", "Local observables with shallow circuits avoid the plateau. The catch: such circuits are often classically simulable.", dict(n=10, local=True, shallow=True), fixed={}, digits=2)]
CH["3.1"] = [C("Into the window", "Core", "map", "frontier", "fid", "Error-free runs (%)", [S("depth", "Depth", 1, 200, 150), S("p", "Two-qubit error (%)", 0.01, 1, 0.3, 0.01, digits=2)], ">=", 10, "A 100-qubit circuit is beyond exact simulation. Find a depth and error rate with at least <b>10%</b> error-free runs and depth of 40 or more.",
    "Gates = 50 × depth. You need p × gates below about 2.3.", "At 0.1% error, 100 qubits survive about 46 layers; at 0.3% only about 15. Hardware quality sets the reachable depth.", dict(depth=40, p=0.1), fixed=dict(n=100), digits=1)]
CH["3.2"] = [C("Copy the quantum model", "Core", "search", "surrogate", "err", "Surrogate error", [S("K", "Surrogate frequencies", 1, 8, 1), S("m", "Sampled points", 4, 60, 30)], "<=", 0.02, "Reproduce the trained quantum model within <b>0.02</b>, using as few calls to the quantum device as you can.",
    "The model has 4 frequencies, so 9 coefficients.", "K = 4 frequencies and at least 9 sample points copy the model exactly.", dict(K=4, m=10), P("Will K = 3 ever be enough?", ["Yes", "No"], 1), digits=3)]
CH["3.3"] = [C("Just enough penalty", "Core", "bus", "qubo", "feasible", "Valid answer (1 = yes)", [S("A", "Penalty weight A", 0, 12, 1, 0.25, digits=2)], ">=", 1, "Find the <b>smallest penalty weight</b> for which the lowest-energy bit string is a valid assignment.",
    "The penalty must exceed the saving from leaving a bus uncharged.", "Here A = 4 is enough. Larger weights also work but squeeze the real cost differences.", dict(A=4), P("With A = 0 the 'best' answer is…", ["The optimal assignment", "Charge nothing"], 1), digits=0)]
CH["3.4"] = [C("Is it better than linear?", "Challenge", "car", "reservoir", "ratio", "Reservoir error ÷ linear error", [S("nq", "Reservoir qubits", 2, 6, 2), S("w", "Past steps fed in", 2, 6, 3), S("noise", "Sensor noise", 0, 0.15, 0.05, 0.01, digits=2)], "<=", 0.92, "Find a configuration where the reservoir's error is at most <b>92%</b> of the linear model's.",
    "More qubits give more features.", "Four qubits manage it at this noise level. Lower the noise to zero and the linear model wins: report more than one configuration.", dict(nq=4, w=3, noise=0.05), view="bars", digits=2)]
CH["3.5"] = [C("Past the classical limit", "Warm-up", "flask", "chem", "log10dim", "log₁₀ of classical configurations", [S("orbitals", "Active orbitals", 2, 80, 4)], ">=", 12, "Find the <b>smallest active space</b> whose exact classical problem exceeds 10¹² configurations.",
    "Around 20 to 24 orbitals.", "24 orbitals: about 10¹²·⁹ configurations, and only 48 qubits.", dict(orbitals=24), digits=1)]
CH["3.6"] = [C("Match the scenarios", "Core", "dice", "qcbm", "kl", "Mismatch (KL divergence)", [S("layers", "Layers", 1, 4, 1), S("epochs", "Epochs", 0, 120, 20, 10)], "<=", 0.01, "Train the Born machine until its mismatch with the target distribution is <b>0.01</b> or less.",
    "One layer cannot represent the correlations.", "Two layers (12 parameters) and about 60 epochs suffice.", dict(layers=2, epochs=60), digits=3)]
CH["3.7"] = [C("One error in a trillion", "Core", "shield", "qec", "log10pL", "log₁₀ of logical error", [S("d", "Code distance", 3, 27, 5, 2), S("p", "Physical error (%)", 0.01, 1.5, 0.1, 0.01, digits=2)], "<=", -12, "With a physical error rate of 0.1%, find the <b>smallest code distance</b> giving a logical error of 10⁻¹² or less.",
    "Each step of 2 in distance gains one factor of ten.", "d = 21 gives 0.1 × 0.1¹¹ = 10⁻¹²: 882 physical qubits per logical qubit.", dict(d=21, p=0.1), fixed=dict(logical=100), digits=1)]
CH["3.8"] = [C("Fit it in a day", "Core", "clock", "budget", "hours", "Machine time (hours)", [S("params", "Parameters", 2, 200, 60), S("shots", "Shots", 100, 10000, 2000, 100), S("iters", "Iterations", 10, 500, 200, 10)], "<=", 24, "The plan (60 parameters, 2,000 shots, 200 iterations, batch 20) needs days. Redesign it to fit in <b>24 hours</b> at 1 ms per shot.",
    "Halve several factors rather than one.", "For example 30 parameters, 1,000 shots, 100 iterations: about 34 hours is still too long, so cut further, or switch to SPSA.", dict(params=20, shots=1000, iters=100), fixed=dict(batch=20, ms=1), digits=1)]
