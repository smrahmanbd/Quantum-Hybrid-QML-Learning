# Reporting checklist for a hybrid QML study

- [ ] Task, data source, splits and pre-processing are described; splits were fixed before modelling.
- [ ] Circuit diagram; number of qubits, depth, two-qubit gates, trainable parameters; encoding and observable.
- [ ] Optimiser, learning rate, batch size, shots per circuit, iterations; number of random seeds (≥ 5).
- [ ] Simulator (and method) or device name, date, reported error rates; error mitigation used.
- [ ] Classical baselines with tuning procedure and budget; a parameter-matched baseline; ablation of the quantum layer.
- [ ] Results as mean ± spread over seeds; a statistical comparison where appropriate.
- [ ] A classical-surrogate or simulability check, or a statement of why it does not apply.
- [ ] Total circuits, shots and machine time used.
- [ ] Limitations: what the study does not show (scale, noise, generality).
- [ ] Code, seeds and data availability.
