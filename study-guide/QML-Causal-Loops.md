# Causal loops in hybrid quantum machine learning

The feedback loops in training, trainability, noise, error correction and the research field, one section per diagram.
Generated from `content/loops.py` by `build.py`; the diagrams are in `causal-loops.html` on the course site.
Notation: `A → B (+)` means B moves the same way as A; `(−)` means the opposite way. B = balancing loop, R = reinforcing loop.

## Who does what

*Orientation.* Before the feedback loops, the division of labour. Only one box in a hybrid model is quantum; everything else is ordinary computing.

Links in the diagram:

- Data → Classical pre-processing [features]
- Classical pre-processing → Quantum circuit (the only quantum box) [angles]
- Quantum circuit (the only quantum box) → Measured averages [shots]
- Measured averages → Classical post-processing [numbers]
- Classical post-processing → Loss [output]
- Loss → Classical optimiser [gradient]
- Classical optimiser → Quantum circuit (the only quantum box) [new parameters]
- Classical post-processing → Prediction or decision [after training]

Data flow left to right; the optimiser closes the one ring, through the loss.

## The hybrid training loop

*Go 1, modules 1.6–1.7.* Training is a balancing loop: the loss creates a gradient, the gradient moves the parameters, and the move lowers the loss. A second, reinforcing loop appears when steps are too large.

- **B1 Learning.** A larger loss gives a larger gradient, a larger step, and the step lowers the loss. The loop settles at a minimum.
  `loss → gradient (+) → step (+) → loss (−)`
- **R1 Overshoot.** If the step is too large it jumps past the minimum, the loss rises, the gradient grows and the next step is larger still.
  `step → overshoot (+) → loss (+) → gradient (+) → step (+)`

Links in the diagram:

- Loss → Measured gradient (+)
- Measured gradient → Size of the parameter step (+)
- Size of the parameter step → Loss (−)
- Size of the parameter step → Overshoot past the minimum (+) (dashed)
- Overshoot past the minimum → Loss (+)
- Learning rate → Size of the parameter step (+)
- Shots per circuit → Noise in the gradient (−)
- Noise in the gradient → Measured gradient [blurs]
- Shots per circuit → Circuit runs used (+)

Shots and the learning rate are set from outside. Few shots add noise to every step; a large learning rate feeds the overshoot loop.

## The trainability dilemma

*Go 2, module 2.8.* Bigger, more expressive circuits have smaller gradients. Designers respond by adding structure, which restores gradients but makes classical simulation easier.

- **B1 Designers add structure.** More expressivity shrinks gradients, training stalls, designers add structure, and structure reduces expressivity until training works again.
  `expressivity → gradient size (−) → training progress (+) → structure added (−) → expressivity (−)`

Links in the diagram:

- Qubits and depth → Expressivity (+)
- Expressivity → Gradient size (−)
- Gradient size → Shots needed per step (−)
- Gradient size → Training progress (+)
- Training progress → Structure added (local, shallow, symmetric) (−)
- Structure added (local, shallow, symmetric) → Expressivity (−)
- Structure added (local, shallow, symmetric) → Classical simulability (+)
- Classical simulability → Case for a quantum advantage (−)
- Expressivity → Case for a quantum advantage (+) (dashed)

One balancing loop, driven by the people designing the circuit, and a chain that leads from structure to the case for quantum advantage.

## Noise, depth and mitigation

*Go 1, module 1.8; Go 2, module 2.8.* Depth collects error, error eats signal, and experimenters respond in two ways: they mitigate, and they push depth up to the point where accuracy becomes marginal again.

- **B1 Mitigate until accurate enough.** When accuracy is poor, more mitigation circuits are run, which improves the estimate.
  `accuracy → mitigation effort (−) → accuracy (+)`
- **B2 Depth creeps to the noise limit.** When results are accurate, people try deeper circuits; depth adds error, cuts signal and brings accuracy back down.
  `accuracy → depth (+) → accumulated error (+) → signal (−) → accuracy (+)`

Links in the diagram:

- Gate error rate → Accumulated error (+)
- Circuit depth → Accumulated error (+)
- Accumulated error → Signal left in the output (−)
- Signal left in the output → Accuracy of the estimate (+)
- Accuracy of the estimate → Mitigation effort (extra circuits) (−)
- Mitigation effort (extra circuits) → Accuracy of the estimate (+)
- Mitigation effort (extra circuits) → Shots spent (+)
- Accuracy of the estimate → Circuit depth (+) (dashed)

Two balancing loops share the accuracy of the estimate. Gate error enters from outside; shots are what mitigation spends.

## Error correction: below and above threshold

*Go 3, module 3.7.* Growing an error-correcting code does two opposite things: it corrects more errors, and it adds more places where errors can happen. Which effect wins depends on the physical error rate.

- **B1 Grow the code.** If the logical error is too high, increase the distance; a larger code corrects more errors per round, and the logical error falls.
  `logical error → code distance (+) → errors corrected (+) → logical error (−)`
- **R1 More qubits, more errors.** A larger code has more qubits and gates, hence more places for errors, which pushes the logical error up and calls for an even larger code.
  `logical error → code distance (+) → physical qubits (+) → error locations (+) → logical error (+)`

Links in the diagram:

- Required logical error → Logical error rate [sets the target]
- Logical error rate → Code distance (+)
- Code distance → Errors corrected per round (+)
- Errors corrected per round → Logical error rate (−)
- Code distance → Physical qubits per logical qubit (+)
- Physical qubits per logical qubit → Places where errors occur (+)
- Places where errors occur → Logical error rate (+)
- Physical error rate → Places where errors occur [weights each place]

Below the threshold the balancing loop B1 wins and logical errors fall. Above it the reinforcing loop R1 wins and a bigger code is worse.

## Claims, scrutiny and standards

*Go 3, modules 3.1–3.2.* The research field has its own loops. Published advantage claims attract attention and more claims; they also attract scrutiny, which raises the standard of evidence.

- **R1 Attention.** Claims attract attention and funding, which produce more claims.
  `claims → attention and funding (+) → claims (+)`
- **B1 Scrutiny.** Claims invite benchmark studies and classical simulations, which raise the standard of evidence and thin out weak claims.
  `claims → scrutiny (+) → standard of evidence (+) → claims (−)`

Links in the diagram:

- Advantage claims published → Attention and funding (+)
- Attention and funding → Advantage claims published (+)
- Advantage claims published → Scrutiny: benchmarks, classical simulation (+)
- Scrutiny: benchmarks, classical simulation → Standard of evidence required (+)
- Standard of evidence required → Advantage claims published (−)
- Standard of evidence required → Careful studies and negative results (+)

A reinforcing loop of attention and a balancing loop of scrutiny. Recent years have strengthened the balancing loop.

