"""Animated teaching figures (SMIL, so pauseAnimations() works): one per module (assets/img/fig/m{id}.svg) plus the
seven method-atlas figures (model-{key}.svg, copied from the matching module figure). Colours use the site's CSS variables."""
import math, os, json, shutil
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "img", "fig")
os.makedirs(OUT, exist_ok=True)
C = dict(l="var(--economy,#8f3520)", p="var(--energy,#0b3954)", s="var(--land,#2f5a1c)", d="var(--water,#04505a)", r="var(--climate,#7a4412)", a="var(--policy,#3f3266)",
         ink="var(--ink,#14283a)", mu="var(--muted,#5d6f7d)", line="var(--line,#d5dde3)", paper="var(--paper,#fff)")
STY = """<style>.t{font-family:"Atkinson Hyperlegible Next",Arial,sans-serif;font-size:15px;fill:var(--ink,#14283a)}.h{font-family:Archivo,Arial,sans-serif;font-weight:700;font-size:18px;fill:var(--ink,#14283a)}
.s{font-family:"Atkinson Hyperlegible Next",Arial,sans-serif;font-size:12.5px;fill:var(--muted,#5d6f7d)}.ax{stroke:var(--line,#d5dde3);stroke-width:1.5}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>"""
CAP = {}


def fig(mid, title, cap, body):
    s = f'<svg class="fig-anim" viewBox="0 0 900 360" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{title}"><title>{title}</title>{STY}<text class="h" x="24" y="32">{title}</text>{body}</svg>'
    open(os.path.join(OUT, f"m{mid}.svg"), "w").write(s); CAP[mid] = [title, cap]


def T(x, y, t, cls="t", anchor="start", fill=None):
    return f'<text class="{cls}" x="{x}" y="{y}" text-anchor="{anchor}"{f' style="fill:{fill}"' if fill else ''}>{t}</text>'


def path(f, x0, x1, X, Y, n=120):
    pts = [(x0 + (x1 - x0) * i / n) for i in range(n + 1)]
    return "M" + " L".join(f"{X(t):.1f},{Y(f(t)):.1f}" for t in pts)


def axes(x, y, w, h, xl="", yl=""):
    return f'<line class="ax" x1="{x}" y1="{y + h}" x2="{x + w}" y2="{y + h}"/><line class="ax" x1="{x}" y1="{y}" x2="{x}" y2="{y + h}"/>' + T(x + w, y + h + 18, xl, "s", "end") + T(x - 6, y + 4, yl, "s", "end")


def draw(d, col, w=3, dur=3, dash="", begin="0s", extra=""):  # a line that draws itself, repeating
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"{extra}><animate attributeName="stroke-dashoffset" values="100;0;0;100" keyTimes="0;0.45;0.9;1" dur="{dur}s" begin="{begin}" repeatCount="indefinite"/></path>'


def dots(pts, col, r=5):
    return "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}"/>' for x, y in pts)


def morph(ds, col, dur=6, w=3, dash=""):
    vals = ";".join(ds + [ds[0]])
    return f'<path d="{ds[0]}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}"><animate attributeName="d" values="{vals}" dur="{dur}s" repeatCount="indefinite"/></path>'


def blink(x, y, t, col, begin, dur=6, cls="t"):
    return f'<text class="{cls}" x="{x}" y="{y}" style="fill:{col}" opacity="0">{t}<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.3;0.4" dur="{dur}s" begin="{begin}" repeatCount="indefinite"/></text>'


def box(x, y, w, h, label, col, sub=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{col}" opacity=".14" stroke="{col}" stroke-width="2"/>' + T(x + w / 2, y + h / 2 + (0 if sub else 5), label, "t", "middle") + (T(x + w / 2, y + h / 2 + 18, sub, "s", "middle") if sub else "")


def token(pathd, col, dur, r=8, begin="0s"):
    return f'<circle r="{r}" fill="{col}"><animateMotion path="{pathd}" dur="{dur}s" begin="{begin}" repeatCount="indefinite"/></circle>'


# ---------- generic templates for this course
def curve_fig(mid, title, cap, curves, xl, yl, x0, x1, y0, y1, notes=(), hl=None, logy=False):
    """curves: (function, colour key, label, dashed). Lines draw themselves one after another."""
    X = lambda x: 80 + (x - x0) / (x1 - x0) * 560; Y = lambda y: 310 - (max(y0, min(y1, y)) - y0) / (y1 - y0) * 250
    b = axes(80, 60, 560, 250, xl, yl)
    if hl is not None: b += f'<line x1="80" x2="640" y1="{Y(hl[0]):.1f}" y2="{Y(hl[0]):.1f}" stroke="{C["r"]}" stroke-dasharray="6 5" stroke-width="2"/>' + T(636, Y(hl[0]) - 7, hl[1], "s", "end", C["r"])
    for i, (f, col, lab, dash) in enumerate(curves):
        b += draw(path(f, x0, x1, X, Y), C[col], 3.5, 7, begin=f"{i * 0.8}s") + f'<rect x="668" y="{84 + i * 30}" width="22" height="5" fill="{C[col]}"/>' + T(698, 92 + i * 30, lab, "s")
    for i, (x, y, t, col) in enumerate(notes): b += blink(x, y, t, C[col], f"{2 + i * 1.6}s", 7)
    fig(mid, title, cap, b)


def circuit_fig(mid, title, cap, nq, gates, notes=(), labels=None):
    """gates: (column, qubit, label, colour key) or (column, control, 'cx', target). A pulse runs along every wire."""
    ys = [110 + i * (190 / max(nq - 1, 1)) if nq > 1 else 190 for i in range(nq)]; X = lambda c: 150 + c * 105; b = ""
    for i, y in enumerate(ys):
        b += f'<line class="ax" x1="90" x2="800" y1="{y:.0f}" y2="{y:.0f}"/>' + T(80, y + 5, (labels or ["|0⟩"] * nq)[i], "t", "end") + token(f"M90,{y:.0f} L800,{y:.0f}", C["d"], 5 + 0.0 * i, 6, f"{i * 0.3}s")
    for g in gates:
        if g[2] == "cx":
            b += f'<line x1="{X(g[0])}" x2="{X(g[0])}" y1="{ys[g[1]]:.0f}" y2="{ys[g[3]]:.0f}" stroke="{C["ink"]}" stroke-width="2.5"/><circle cx="{X(g[0])}" cy="{ys[g[1]]:.0f}" r="7" fill="{C["ink"]}"/><circle cx="{X(g[0])}" cy="{ys[g[3]]:.0f}" r="14" fill="{C["paper"]}" stroke="{C["ink"]}" stroke-width="2.5"/>' + T(X(g[0]), ys[g[3]] + 6, "+", "h", "middle")
        else:
            w = 30 + 9 * len(g[2]); b += f'<rect x="{X(g[0]) - w / 2}" y="{ys[g[1]] - 21:.0f}" width="{w}" height="42" rx="8" fill="{C["paper"]}" stroke="{C[g[3]]}" stroke-width="2.5"><animate attributeName="stroke-width" values="2.5;5;2.5" dur="5s" begin="{g[0] * 0.55:.2f}s" repeatCount="indefinite"/></rect>' + T(X(g[0]), ys[g[1]] + 5, g[2], "t", "middle")
    for i, (x, y, t, col) in enumerate(notes): b += blink(x, y, t, C[col], f"{1.5 + i * 1.5}s", 6)
    fig(mid, title, cap, b)


def bars_fig(mid, title, cap, labels, sets, legend):
    """sets: list of (values, colour key); bars grow, groups side by side."""
    n = len(labels); top = max(max(v) for v, _ in sets) * 1.15; bw = 520 / n / (len(sets) + 0.6); b = f'<line class="ax" x1="80" x2="640" y1="310" y2="310"/>'
    for i, lab in enumerate(labels):
        x0 = 100 + i * 520 / n; b += T(x0 + bw * len(sets) / 2, 330, lab, "s", "middle")
        for k, (v, col) in enumerate(sets):
            hgt = v[i] / top * 240; b += f'<rect x="{x0 + k * bw:.1f}" width="{bw - 3:.1f}" rx="3" fill="{C[col]}" y="{310 - hgt:.1f}" height="{hgt:.1f}"><animate attributeName="height" values="0;{hgt:.1f};{hgt:.1f}" keyTimes="0;0.4;1" dur="6s" begin="{k * 0.9}s" repeatCount="indefinite"/><animate attributeName="y" values="310;{310 - hgt:.1f};{310 - hgt:.1f}" keyTimes="0;0.4;1" dur="6s" begin="{k * 0.9}s" repeatCount="indefinite"/></rect>'
    for k, lab in enumerate(legend): b += f'<rect x="668" y="{84 + k * 30}" width="22" height="12" rx="2" fill="{C[sets[k][1]]}"/>' + T(698, 95 + k * 30, lab, "s")
    fig(mid, title, cap, b)


def loop_fig(mid, title, cap, boxes, note=""):
    """boxes: (label, sub, colour key) placed round a ring; a token circulates."""
    n = len(boxes); cx, cy, rx, ry = 420, 195, 280, 105; pts = [(cx + rx * math.cos(-math.pi / 2 + 2 * math.pi * i / n), cy + ry * math.sin(-math.pi / 2 + 2 * math.pi * i / n)) for i in range(n)]
    ring = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts + [pts[0]]); b = f'<path d="{ring}" fill="none" stroke="{C["line"]}" stroke-width="3"/>' + token(ring, C["l"], 8, 9) + token(ring, C["d"], 8, 6, "4s")
    for (lab, sub, col), (x, y) in zip(boxes, pts): b += f'<rect x="{x - 88:.0f}" y="{y - 28:.0f}" width="176" height="56" rx="10" fill="{C["paper"]}"/>' + box(x - 88, y - 28, 176, 56, lab, C[col], sub)
    if note: b += T(cx, cy + 5, note, "s", "middle")
    fig(mid, title, cap, b)


cos, sin, exp, pi, log10 = math.cos, math.sin, math.exp, math.pi, math.log10
# ---------- Go 1
curve_fig("1.1", "Every extra qubit doubles the description", "Memory needed to store the state of n qubits, on a logarithmic scale; a laptop's 16 GiB is passed at 30 qubits.", [(lambda n: log10(16) + n * log10(2), "p", "log₁₀ bytes for n qubits", "")], "qubits", "log₁₀ bytes", 0, 60, 0, 20, [(300, 250, "30 qubits: 16 GiB", "r"), (470, 150, "50 qubits: 16 million GiB", "p")], (log10(16 * 2 ** 30), "laptop memory"))
curve_fig("1.2", "Tilt sets the chance of reading 1", "As the qubit's arrow tilts from |0⟩ to |1⟩, the chance of reading 1 rises as sin²(θ/2).", [(lambda t: sin(t * pi / 360) ** 2, "p", "P(1) = sin²(θ/2)", ""), (lambda t: cos(t * pi / 180) / 2 + 0.5, "d", "(⟨Z⟩ + 1)/2", "")], "tilt θ (degrees)", "probability", 0, 180, 0, 1, [(270, 200, "θ = 60°: 25%", "p"), (380, 140, "θ = 90°: 50/50", "r")])
curve_fig("1.3", "Estimates settle slowly: the 1/√N law", "The typical error of an estimate from N shots; a hundred times more shots buy only ten times more accuracy.", [(lambda n: 0.433 / math.sqrt(n), "r", "error = √(p(1−p)/N)", "")], "shots N", "typical error", 20, 2000, 0, 0.1, [(180, 120, "100 shots: ±0.043", "r"), (420, 280, "1,875 shots: ±0.010", "p")])
circuit_fig("1.4", "Split, shift the phase, recombine", "The first H splits the qubit into two paths, RZ delays one, and the second H makes them interfere: P(0) = cos²(φ/2).", 1, [(0, 0, "H", "p"), (2, 0, "RZ(φ)", "l"), (4, 0, "H", "p"), (5.6, 0, "measure", "s")], [(150, 290, "φ = 0: always 0", "p"), (380, 290, "φ = 180°: always 1", "r"), (620, 290, "peek: 50/50", "mu")])
circuit_fig("1.5", "H then CNOT makes a Bell pair", "A Hadamard superposes the first qubit and a CNOT links the second to it: (|00⟩ + |11⟩)/√2. The pair scores 2.83 in the CHSH test.", 2, [(0.5, 0, "H", "p"), (2, 0, "cx", 1), (4.5, 0, "A", "a"), (4.5, 1, "B", "a")], [(300, 205, "outcomes always agree", "p"), (560, 205, "CHSH: 2.83 > 2", "r")], ["Alice |0⟩", "Bob |0⟩"])
curve_fig("1.6", "Gradient descent turns the angle downhill", "The loss of the one-qubit model as its angle is trained; a good learning rate reaches zero in a few steps.", [(lambda s: 2.02 * exp(-0.9 * s), "p", "good learning rate", ""), (lambda s: 2.02 * exp(-0.12 * s), "d", "too small", ""), (lambda s: 1.0 + 0.9 * cos(2.6 * s) * exp(-0.02 * s), "r", "too large: overshoots", "")], "training step", "loss", 0, 30, 0, 2.2)
loop_fig("1.7", "The hybrid loop", "A classical optimiser sends angles; the quantum processor returns averages from shots; the loss closes the loop.", [("Optimiser", "new angles", "l"), ("Quantum circuit", "run for many shots", "p"), ("Averages", "with shot noise", "d"), ("Loss", "compare with targets", "l")], "every lap costs circuits × shots")
curve_fig("1.8", "Errors compound with every gate", "The chance that a circuit runs without any error, for three gate error rates.", [(lambda g: 0.9999 ** g, "s", "0.01% per gate", ""), (lambda g: 0.999 ** g, "p", "0.1% per gate", ""), (lambda g: 0.99 ** g, "r", "1% per gate", "")], "two-qubit gates", "error-free probability", 0, 3000, 0, 1, [(330, 150, "useful size ≈ 1/p gates", "ink")])
# ---------- Go 2
circuit_fig("2.1", "A simulator applies gates to an array", "Three qubits: H then two CNOTs build the GHZ state. The simulator stores 8 amplitudes and updates them gate by gate.", 3, [(0.5, 0, "H", "p"), (2, 0, "cx", 1), (3.5, 0, "cx", 2), (5.6, 1, "|000⟩+|111⟩", "s")], [(170, 330, "8 amplitudes: [1,0,0,0,0,0,0,0] → [.71,0,0,0,0,0,0,.71]", "mu")], ["q0 |0⟩", "q1 |0⟩", "q2 |0⟩"])
tgt = lambda x: 0.6 * sin(x) + 0.4 * sin(3 * x)
curve_fig("2.2", "More encodings, more frequencies", "The best fit to a target containing sin 3x with one, two and three encoding repetitions.", [(tgt, "mu", "target", ""), (lambda x: 0.6 * sin(x), "r", "L = 1 or 2: frequency 3 missing", ""), (tgt, "p", "L = 3: exact", "")], "input x", "output", -pi, pi, -1.1, 1.1)
circuit_fig("2.3", "Encode, rotate, entangle, read", "One layer of the classifier: data enter as RX rotations, trainable RY gates surround a CNOT, and ⟨Z₀Z₁⟩ gives the class.", 2, [(0, 0, "RX(2x₁)", "d"), (0, 1, "RX(2x₂)", "d"), (1.5, 0, "RY(θ₁)", "l"), (1.5, 1, "RY(θ₂)", "l"), (2.8, 0, "cx", 1), (4.1, 0, "RY(θ₃)", "l"), (4.1, 1, "RY(θ₄)", "l"), (5.7, 0, "⟨Z₀Z₁⟩", "a")], [(120, 330, "blue: data", "d"), (330, 330, "red: trainable", "l"), (560, 330, "purple: readout", "a")])
curve_fig("2.4", "Finite differences amplify shot noise", "Error of two gradient estimates with 200 shots: finite differences are noisy for small steps and biased for large ones.", [(lambda e: min(0.6, math.sqrt(0.0025 / (2 * e * e) * 1.5 + (0.866 * (1 - sin(e) / e)) ** 2)), "r", "finite difference", ""), (lambda e: 0.025, "p", "parameter shift", "")], "step ε (radians)", "gradient error", 0.02, 1.5, 0, 0.6, [(170, 110, "tiny ε: noise ÷ ε", "r"), (470, 285, "shift of 90°: exact", "p")])
curve_fig("2.5", "Kernel values vanish as qubits grow", "The typical overlap between two encoded random points halves with every qubit; a smaller encoding scale slows the collapse.", [(lambda n: n * log10(0.5), "r", "scale 1: 2⁻ⁿ", ""), (lambda n: n * log10(0.5 + 0.5 * (sin(0.3 * pi) / (0.3 * pi)) ** 2), "p", "scale 0.3", "")], "qubits", "log₁₀ kernel", 1, 20, -6.5, 0, [(400, 250, "10⁻⁶: millions of shots", "r")])
curve_fig("2.6", "VQE rolls downhill on the energy curve", "Energy of the two-qubit hydrogen model against the circuit angle; the minimum lies 20 mHa below Hartree–Fock.", [(lambda t: -1.0411 - 0.7958 * cos(t * pi / 180) + 0.1809 * sin(t * pi / 180), "p", "E(θ)", "")], "θ (degrees)", "energy (hartree)", -90, 90, -1.9, -0.9, [(300, 300, "minimum near −13°", "p"), (390, 255, "θ = 0: Hartree–Fock", "r")], (-1.857, "exact ground state"))
bars_fig("2.7", "QAOA shifts probability to good cuts", "Distribution of cut sizes on a 4-node ring: random guessing against one tuned QAOA layer.", ["cut 0", "cut 2", "cut 4"], [([12.5, 75, 12.5], "mu"), ([3.4, 43.1, 53.5], "p")], ["random guess", "QAOA, one layer"])
curve_fig("2.8", "Gradients vanish for deep global circuits", "Variance of a gradient for random circuits: exponential decay with a global loss, none for a shallow local one.", [(lambda n: -0.8 - 0.336 * (n - 2), "r", "deep, global loss", ""), (lambda n: -0.48 - 0.11 * (n - 2), "d", "deep, local loss", ""), (lambda n: -0.5, "p", "shallow, local loss", "")], "qubits", "log₁₀ variance", 2, 10, -4, 0, [(360, 250, "barren plateau", "r")])
# ---------- Go 3
curve_fig("3.1", "The window between two walls", "Error-free probability against depth for 100 qubits. Below about 50 qubits a laptop simulates the circuit; too deep and noise wins.", [(lambda d: 50 * d * log10(0.999), "p", "0.1% gate error", ""), (lambda d: 50 * d * log10(0.997), "r", "0.3% gate error", "")], "depth (layers)", "log₁₀ error-free probability", 0, 150, -6, 0, [(140, 100, "useful window", "p"), (400, 290, "noise wins", "r")], (-2, "noise floor"))
qm = lambda x: 0.1 + 0.5 * cos(x) - 0.4 * sin(2 * x) + 0.25 * cos(3 * x) + 0.2 * sin(4 * x)
curve_fig("3.2", "A classical surrogate copies the quantum model", "A trained quantum model with four frequencies, and classical fits with two and four frequencies.", [(qm, "mu", "trained quantum model", ""), (lambda x: 0.1 + 0.5 * cos(x) - 0.4 * sin(2 * x), "r", "surrogate, 2 frequencies", ""), (qm, "p", "surrogate, 4 frequencies", "")], "input x", "output", -pi, pi, -1.5, 1.5)
bars_fig("3.3", "Penalties make the cheapest answer valid", "Cost and rule violations of the lowest-energy bit string for three penalty weights in the bus-charging problem.", ["A = 0", "A = 2", "A = 3.5", "A = 4"], [([0, 1, 5, 12], "d"), ([6, 4, 2, 0], "r")], ["cost of the best string", "rule violations"])
flow = lambda t: 0.5 + 0.28 * sin(2 * pi * t / 24) + 0.12 * sin(2 * pi * t / 6 + 1) * sin(2 * pi * t / 24)
curve_fig("3.4", "Forecasting a daily traffic pattern", "The measured flow and a one-step forecast; the honest question is how it compares with a linear model.", [(flow, "mu", "measured flow", ""), (lambda t: flow(t - 0.6) * 0.97 + 0.015, "p", "reservoir forecast", ""), (lambda t: flow(t - 1), "r", "'same as now'", "")], "hour", "normalised flow", 0, 72, 0, 1)
curve_fig("3.5", "Qubits grow linearly, classical cost exponentially", "For M active orbitals: qubits needed (scaled) against the size of the exact classical problem.", [(lambda m: 2 * (math.lgamma(m + 1) - 2 * math.lgamma(m / 2 + 1)) / math.log(10), "r", "log₁₀ classical configurations", ""), (lambda m: 2 * m / 10, "p", "qubits ÷ 10", "")], "active orbitals M", "size", 2, 80, 0, 46, [(210, 250, "≈ 20 orbitals: exact limit", "r"), (430, 150, "FeMoco: 54–76 orbitals", "ink")])
bars_fig("3.6", "A Born machine learns a distribution", "Target probabilities of eight scenarios and the trained three-qubit Born machine.", ["000", "001", "010", "011", "100", "101", "110", "111"], [([2, 10, 24, 10, 4, 14, 28, 8], "mu"), ([1.9, 9.9, 24.1, 10, 4.2, 14, 27.9, 8], "p")], ["target", "Born machine (2 layers)"])
curve_fig("3.7", "Below threshold, bigger codes win", "Logical error against code distance: it falls exponentially when the physical error is below threshold and rises above it.", [(lambda d: -1 + (d + 1) / 2 * log10(0.1), "p", "p = 0.1%", ""), (lambda d: -1 + (d + 1) / 2 * log10(0.5), "d", "p = 0.5%", ""), (lambda d: min(0, -1 + (d + 1) / 2 * log10(1.3)), "r", "p = 1.3% (above threshold)", "")], "code distance d", "log₁₀ logical error", 3, 27, -15, 0)
loop_fig("3.8", "The study pipeline", "Question, budget, staged experiments with baselines, and an honest report.", [("Question", "can it fail?", "a"), ("Shot budget", "hours of machine time", "r"), ("Exact simulation", "debug, baselines", "s"), ("Noise, hardware", "reduced instance", "p"), ("Report", "sizes, seeds, limits", "d")], "baselines and ablation at every stage")
json.dump(CAP, open(os.path.join(OUT, "captions.json"), "w"), ensure_ascii=False, indent=0)
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from models import MODELS
for m in MODELS: shutil.copy(os.path.join(OUT, f"m{m['fig']}.svg"), os.path.join(OUT, f"model-{m['key']}.svg"))
print(len(CAP), "figures")
