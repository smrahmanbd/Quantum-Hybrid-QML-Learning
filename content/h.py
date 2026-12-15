"""Small helpers to write module content compactly."""
def N(id, label, sub, x, y, sys, detail, w=170, h=64):
    return dict(id=id, label=label, sub=sub, x=x, y=y, w=w, h=h, sys=sys, detail=detail)
def E(a, b, label="", sys=None):
    d = {"from": a, "to": b, "label": label}
    if sys: d["sys"] = sys
    return d
def T(focus, text, edges=None):
    d = dict(focus=focus, text=text)
    if edges: d["edges"] = edges
    return d
def Q(q, options, answer, explain):
    return dict(q=q, options=options, answer=answer, explain=explain)
def G(term, d): return dict(term=term, **{"def": d})
def RS(title, url, why): return dict(title=title, url=url, why=why)
def S(heading, html, mm): return dict(heading=heading, html=html, mm=mm)
def C(after, kind, title, html): return dict(after=after, kind=kind, title=title, html=html)

# ---- compact helpers for this course
SLOTS = [(140, 110), (140, 330), (450, 220), (760, 110), (760, 330), (450, 440)]
def D(title, caption, nodes, edges, tour):
    """nodes: (id, label, sub, sys, detail) placed on six fixed slots; edges: 'a>b:label a>c'; tour: (ids, text)."""
    ns = [N(i, l, s, SLOTS[k][0], SLOTS[k][1], sy, d, w=190 if k == 2 else 170) for k, (i, l, s, sy, d) in enumerate(nodes)]
    es = []
    for e in edges.split(" | "):
        ab, _, lab = e.partition(":"); a, b = ab.split(">"); es.append(E(a.strip(), b.strip(), lab.strip()))
    pairs = {(e["from"], e["to"]) for e in es}
    ts = [T(list(f), t, [[a, b] for a, b in pairs if a in f and b in f] or None) for f, t in tour]
    return dict(title=title, caption=caption, nodes=ns, edges=es, tour=ts)
def PY(title, source, explain, expected): return dict(title=title, lang="python", runnable=True, source=source, explain=explain, expected=expected)
def FILE(title, file, explain, expected=""): return dict(title=title, lang="python", file=file, runnable=False, explain=explain, expected=expected)
SIM = "import numpy as np\ndef gate(state, U, q, n):            # apply a 2x2 gate U to qubit q of an n-qubit state\n    psi = np.moveaxis(state.reshape([2]*n), n-1-q, 0)\n    psi = np.tensordot(U, psi, axes=1)\n    return np.moveaxis(psi, 0, n-1-q).reshape(-1)\ndef cnot(state, c, t, n):\n    psi = state.reshape([2]*n).copy(); idx = [slice(None)]*n; idx[n-1-c] = 1\n    psi[tuple(idx)] = np.flip(psi[tuple(idx)], axis=(n-1-t) - (1 if t < c else 0))\n    return psi.reshape(-1)\nH = np.array([[1, 1], [1, -1]]) / np.sqrt(2)\nRY = lambda t: np.array([[np.cos(t/2), -np.sin(t/2)], [np.sin(t/2), np.cos(t/2)]])\n"
