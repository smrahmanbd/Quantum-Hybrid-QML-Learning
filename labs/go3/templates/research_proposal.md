# Hybrid QML research proposal (template)

1. **Question.** State it so that the answer could be "no". Name the data regime and the structure the quantum model is meant to exploit.
2. **Why quantum?** One paragraph: the reason (symmetry, quantum data, sampling hardness, small-data generalisation) and the reference that supports it.
3. **Data.** Source, size, features, pre-processing, and the train/validation/test split (by time for time series). Fixed before modelling.
4. **Models.** Circuit diagram, qubits, depth, parameters, encoding, observable. Classical baselines: one parameter-matched, one strong off-the-shelf. Ablation plan.
5. **Budget.** (2P + 1) × batch × iterations × shots; machine time per platform; simulator time. Where SPSA or classical pre-training reduces it.
6. **Stages.** Exact simulation → shot noise → device noise model → reduced hardware run with mitigation.
7. **Analysis.** Metrics, number of seeds, statistical comparison, classical-surrogate test.
8. **What would count against the hypothesis.**
9. **Limitations expected.** Size, noise, simulability, generality.
10. **Open materials.** Code, seeds, data access.
