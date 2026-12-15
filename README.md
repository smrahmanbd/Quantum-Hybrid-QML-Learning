# Quantum computing and hybrid quantum machine learning in three goes

An open, interactive course on **quantum computing** and **hybrid quantum machine learning (QML)**, built like [GCAM-Learning](https://github.com/smrahmanbd/GCAM-Learning): you go through the whole subject three times, each time deeper.

| Go | Level | Modules | Focus |
|---|---|---|---|
| 1 · Foundations | Introductory | 8 | What quantum computing and hybrid QML are; qubits and superposition; measurement and shots; gates and interference; entanglement; a circuit that learns; the hybrid loop; noise and honest expectations |
| 2 · Build and Implement | Intermediate | 8 | A statevector simulator from scratch; data encoding and feature maps; a variational classifier; gradients on hardware; quantum kernels; VQE; QAOA; barren plateaus and error mitigation |
| 3 · Research Frontier | Advanced | 8 | State of the field; honest benchmarking and classical surrogates; optimisation for transport and energy; QML for traffic and mobility data; quantum simulation for energy materials; generative models; error correction; designing and reporting a study |

**Live site:** https://smrahmanbd.github.io/Quantum-Hybrid-QML-Learning/

Every module page has an animated figure, an interactive diagram with a guided tour, an explorer (an exact few-qubit simulation in your browser), a simulation challenge, Python that runs in the browser, spoken narration in English and Arabic, a zooming mind map, a memory-palace stop, a quiz and a reading list.

## What else is on the site

- **Field guide 2026** (`field-guide.html`): how big a problem hybrid QML can handle, current trends, and the model families.
- **Model atlas** (`models.html`): ten families of quantum and hybrid models, each with an animation, a simulator, a mind map and a discussion.
- **Concept atlas** (`concepts.html`): 32 ideas with plain explanations, equations, worked examples and calculators.
- **Causal loop atlas** (`causal-loops.html`, slide decks in `decks/`): feedback loops in training, trainability, noise, error correction and the research field.
- **Paper studies** (`papers.html`): 14 landmark papers, each as question, method, finding and caveat.
- **Concept spiral**, **question bank** (96 questions with spaced repetition), **glossary**, **toolkit**, a **study guide** (`study-guide/`), three **PDF handbooks**, mind-map PDFs and two **lab kits** (`downloads/`).

## Build

```bash
cd content && python3 make.py && python3 validate.py m*.json && cd ..   # modules from go1.py, go2.py, go3.py; runs every code example
python3 -c "import sys, json; sys.path.insert(0, 'content'); from challenges import CH; json.dump(CH, open('/tmp/ch.json', 'w'))" && node content/check_challenges.js /tmp/ch.json
python3 content/figs.py          # animated figures
python3 content/handbooks.py     # handbooks, mind-map PDFs, lab kits (needs Playwright)
python3 build.py                 # static site
python3 -m http.server           # open http://localhost:8000
```

## Structure

- `content/go1.py`, `go2.py`, `go3.py`: the source of every module. `content/models.py`, `concepts.py`, `loops.py`, `papers.py`, `threads.py`, `challenges.py`: the atlases, paper studies, spiral and challenges.
- `assets/js/core.js`: a small exact statevector simulator and the numerical cores shared by every explorer and challenge. `widgets.js` draws the explorers.
- `labs/qsim.py`: the same simulator in NumPy. `labs/go1`–`go3`: every in-browser example as a script, plus PennyLane versions (`*_pennylane.py`, tested with PennyLane 0.45) and templates for a proposal and a reporting checklist.

## Notes

- Explorers and labs are exact simulations of a few qubits, or clearly labelled rules of thumb with illustrative numbers. They are not hardware results.
- The course states plainly where quantum advantage is proven and where it is not. The field guide reflects the literature as of December 2026 and will date.
- Paper summaries are in the course's own words; arXiv identifiers in the reading lists should be checked against the originals before citing.
- Independent teaching material by Syed Masiur Rahman (KFUPM).
