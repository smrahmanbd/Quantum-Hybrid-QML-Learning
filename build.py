"""Build 'Quantum computing and hybrid quantum machine learning in three goes' (static site) from content/m*.json.  Usage: python3 build.py"""
import json, glob, os, html, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "content"))
from qbank import Q as QB
from qhooks import H as QH, PALACE
from threads import THREADS
from challenges import CH
from models import MODELS
from concepts import GROUPS as CGROUPS
from loops import MODELS as CLOOPS
from papers import P as PAPERS
ICONS = json.load(open(os.path.join(ROOT, "content", "icons.json")))
# Course "systems" are written in the content with their own keys and mapped onto the six colour slots of the stylesheet.
CMAP = dict(learn="economy", quantum="energy", circuit="land", data="water", noise="climate", apply="policy", model="neutral", neutral="neutral")
def cm(k): return CMAP.get(k, k)
SYSICON = dict(economy="sliders", energy="spark", land="grid4", water="chart", climate="warn", policy="route", neutral="layers", data="chart")
LEAFKW = [("qubit", "spark"), ("amplitude", "waves"), ("superpos", "waves"), ("phase", "pulse"), ("interfer", "waves"), ("entangle", "link"), ("bell", "link"), ("cnot", "link"), ("gate", "grid4"), ("circuit", "grid4"),
          ("shot", "dice"), ("sampl", "dice"), ("measure", "ruler"), ("probab", "dice"), ("born", "dice"), ("loss", "target"), ("gradient", "arrows"), ("shift", "arrows"), ("optimis", "sliders"), ("learning rate", "sliders"),
          ("train", "sliders"), ("kernel", "grid"), ("svm", "grid"), ("encod", "door"), ("fourier", "waves"), ("frequen", "waves"), ("feature", "door"), ("noise", "warn"), ("error", "shield"), ("mitigat", "shield"), ("threshold", "shield"),
          ("logical", "shield"), ("code", "shield"), ("plateau", "warn"), ("barren", "warn"), ("fidelity", "gauge"), ("depth", "stack"), ("simul", "cpu"), ("classical", "cpu"), ("baseline", "scale"), ("ablation", "search"), ("surrogate", "box"),
          ("energy", "flask"), ("hamilton", "flask"), ("molecul", "flask"), ("orbital", "flask"), ("chem", "flask"), ("battery", "bolt"), ("qaoa", "route"), ("cut", "split"), ("qubo", "route"), ("penalt", "warn"), ("rout", "route"),
          ("bus", "bus"), ("charg", "bolt"), ("traffic", "car"), ("forecast", "chart"), ("reservoir", "pulse"), ("time", "timer"), ("budget", "coin"), ("cost", "coin"), ("hardware", "cpu"), ("seed", "dice"), ("report", "pen"),
          ("advantage", "flag"), ("proven", "flag"), ("data", "chart"), ("model", "layers"), ("memory", "stack"), ("question", "search"), ("claim", "megaphone")]


def leaf_icon(t):
    tl = t.lower()
    return next((ic for k, ic in LEAFKW if k in tl), None)


FIGDIR = os.path.join(ROOT, "assets", "img", "fig")
FIGCAP = json.load(open(os.path.join(FIGDIR, "captions.json"))) if os.path.exists(os.path.join(FIGDIR, "captions.json")) else {}


def figure_html(mid):
    f = os.path.join(FIGDIR, f"m{mid}.svg")
    if not os.path.exists(f): return ""
    t, cap = FIGCAP.get(mid, ["", ""])
    return (f'<figure class="figure-card">{open(f, encoding="utf-8").read()}<figcaption><b>Picture it: {esc(t)}.</b> <span>{esc(cap)}</span>'
            f'<button class="btn quiet fig-play" type="button">Pause animation</button></figcaption></figure>')


def icon_svg(name, cls=""):
    return f'<svg viewBox="0 0 24 24" class="{cls}" aria-hidden="true"><path d="{ICONS.get(name, "")}"/></svg>'


def threads_html(mid):
    out = []
    for t in THREADS:
        stops = t["stops"]
        idx = next((i for i, st in enumerate(stops) if st[0] == mid), None)
        if idx is None: continue
        steps = "".join(f'<div class="thread-step g{i + 1}{" here" if i == idx else ""}"><div class="tgo">Go {i + 1} · <a href="{slug_of(st[0])}.html">{st[0]}</a></div>{esc(st[1])}</div>' for i, st in enumerate(stops))
        rec = ""
        if idx > 0:
            q, a = stops[idx - 1][2], stops[idx - 1][3]
            rec = f'<div class="thread-recall"><b>Recall from Go {idx}:</b> {esc(q)} <button class="btn quiet" type="button">Show answer</button><div class="ans">{esc(a)}</div></div>'
        else:
            rec = f'<div class="thread-recall"><b>Looking ahead:</b> this idea returns in Go 2 (module {stops[1][0]}) and Go 3 (module {stops[2][0]}), each time deeper.</div>'
        out.append(f'<div class="thread"><h4>{icon_svg(t["icon"])}Concept thread: {esc(t["name"])}</h4><div class="thread-steps">{steps}</div>{rec}</div>')
    if not out: return ""
    return '<h3>The same idea in three goes</h3><p class="small muted">Every core idea comes back in each go, one level deeper. <a href="../spiral.html">See all concept threads</a>.</p>' + "".join(out)


SLUGS = {}


def slug_of(mid):
    return SLUGS.get(mid, "")
SYS = ["economy", "energy", "land", "water", "climate", "policy"]
SYSNAME = dict(economy="Learning and optimisation", energy="Quantum states", land="Gates and circuits", water="Data and encoding", climate="Noise and limits", policy="Applications")
SITE = "Quantum computing and hybrid QML in three goes"
VER = "20261215a"  # cache-busting tag for CSS/JS
esc = lambda s: html.escape(str(s), quote=True)

# ------------------------------------------------------------------ the three goes
GO = {
    1: dict(name="Foundations", short="Foundations", depth="Introductory",
            promise="Understand what a quantum computer is and how a hybrid quantum model learns: qubits, measurement and shots, gates and interference, entanglement, trainable circuits, the hybrid loop, and the limits set by noise.",
            style="Pictures and simulators first. Every idea has an animated figure, an interactive diagram, a simulator where you predict and then check, and a small calculation. No physics background is assumed.",
            need="School mathematics (sines, squares, a little probability) and curiosity. Every simulator runs in your browser.",
            produce=["Plain-language explanations of qubits, superposition, interference and entanglement", "Small calculations by hand: a measurement probability, a shot count, a parameter-shift gradient", "A realistic sense of what today's quantum computers can and cannot do"],
            entry=[("A qubit differs from a bit because it…", ["Is faster", "Can be in a superposition of 0 and 1", "Stores two bits", "Never has errors"], 1, "Its state is a blend described by two amplitudes."),
                   ("Measuring a qubit gives…", ["Its amplitudes", "A single 0 or 1", "Both values", "Nothing"], 1, "One bit per shot."),
                   ("In a hybrid algorithm the classical computer…", ["Does nothing", "Optimises the circuit's parameters", "Stores the qubits", "Removes noise"], 1, "It runs the optimiser.")],
            exit=["I can compute measurement probabilities from a qubit's tilt", "I can plan the number of shots for a target accuracy", "I can explain interference and entanglement with a circuit each",
                  "I can do one parameter-shift gradient step by hand", "I can estimate whether a circuit is too deep for a given gate error"],
            handbook="downloads/Go1-Handbook-Quantum-Foundations.pdf", kit=None),
    2: dict(name="Build and Implement", short="Build", depth="Intermediate",
            promise="Build the working parts of hybrid quantum machine learning step by step: a simulator, data encodings, a variational classifier, hardware-style gradients, quantum kernels, VQE, QAOA, and the tools for trainability and noise.",
            style="Step-by-step builds. Each module walks through the method, then you run it in Python in your browser on a 12-line simulator, with PennyLane versions to download.",
            need="Go 1, or its exit check. Basic Python and NumPy. Every lab runs in the browser; PennyLane is needed only for the downloadable versions.",
            produce=["A statevector simulator you wrote yourself", "A trained variational classifier and a quantum-kernel classifier, each with a held-out test", "VQE for a hydrogen model and QAOA for MaxCut", "A measurement of a barren plateau and a zero-noise extrapolation"],
            entry=[("The parameter-shift rule evaluates a circuit at…", ["θ only", "θ ± 90°", "θ ± a tiny step", "random angles"], 1, "Two shifted runs give the exact slope."),
                   ("n qubits are described by…", ["n numbers", "2n numbers", "2ⁿ amplitudes", "n² numbers"], 2, "The state space doubles per qubit."),
                   ("Fidelity of a circuit with G gates and error p per gate is about…", ["1 − p", "(1 − p)^G", "p × G", "1/G"], 1, "Errors compound.")],
            exit=["I can write and test a small statevector simulator", "I can choose an encoding and say which functions the model can express",
                  "I can train and honestly evaluate a variational classifier and a kernel classifier", "I can run VQE and QAOA and explain their limits", "I can diagnose a barren plateau and apply zero-noise extrapolation"],
            handbook="downloads/Go2-Handbook-Hybrid-QML-Build.pdf", kit="downloads/go2-kit.zip"),
    3: dict(name="Research Frontier", short="Research", depth="Advanced",
            promise="Judge and design research in hybrid quantum machine learning: where advantage could come from, honest benchmarking, optimisation for transport and energy, mobility data, energy materials, generative models, error correction, and study design.",
            style="Each module reads like a research brief: the problem, what is established, a working lab, and open questions, with transport, energy and sustainability as the application lens.",
            need="Go 2, or its exit check. Python. PennyLane for some labs. No access to quantum hardware is required.",
            produce=["A map that places any proposed circuit between classical simulability and noise", "A benchmarking protocol with baselines, ablation and a classical-surrogate test", "A QUBO for a charging assignment, a quantum reservoir forecaster and a Born machine, each compared with a baseline",
                     "A shot budget, proposal outline and reporting checklist for your own study"],
            entry=[("A barren plateau is…", ["A hardware fault", "A region where gradients vanish exponentially with qubits", "A kind of kernel", "An error-correcting code"], 1, "Module 2.8."),
                   ("A quantum kernel is…", ["A trained circuit", "The overlap between two encoded states", "A noise model", "A loss function"], 1, "Module 2.5."),
                   ("The variational principle says the trial energy is…", ["Never below the ground state", "Always below it", "Equal to it", "Random"], 0, "Module 2.6.")],
            exit=["I can place a proposal on the simulability–noise map", "I can design a fair quantum-versus-classical comparison", "I can formulate a transport decision as a QUBO and state its qubit cost",
                  "I can explain which applications have the firmest case for advantage", "I can budget and report a hybrid QML study honestly"],
            handbook="downloads/Go3-Handbook-Hybrid-QML-Research.pdf", kit="downloads/go3-research-kit.zip"),
}

# module page section names differ by go: the same content, a different reading order and voice
LABELS = {
    1: dict(overview="Start here", picture="Look", explore="Predict, then check", challenge="Simulation challenges", parts="The parts", code="Try a quick calculation", take="Remember", quiz="Check yourself", more="Words and links"),
    2: dict(overview="Start here", picture="Connections map", explore="Play with it", challenge="Simulation challenges", parts="The parts", code="Build it", take="Remember", quiz="Check yourself", more="Words and links"),
    3: dict(overview="Research brief", picture="The argument at a glance", explore="Stress-test it", challenge="Research challenges", parts="Key elements", code="Implement it", take="Research notes", quiz="Check yourself", more="Reading list"),
}
ORDER = {1: ["overview", "picture", "explore", "challenge", "sections", "parts", "code", "mindmap", "take", "quiz", "more"],
         2: ["overview", "picture", "parts", "sections", "code", "explore", "challenge", "mindmap", "take", "quiz", "more"],
         3: ["overview", "picture", "sections", "parts", "code", "explore", "challenge", "mindmap", "take", "quiz", "more"]}


def load():
    mods = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(ROOT, "content", "m*.json")))]
    for m in mods:
        m["systems"] = [cm(x) for x in m["systems"]]
        for n in m["diagram"]["nodes"]: n["sys"] = cm(n.get("sys", "neutral"))
        for e in m["diagram"].get("edges", []):
            if e.get("sys"): e["sys"] = cm(e["sys"])
    mods.sort(key=lambda m: (m["go"], [int(x) for x in m["id"].split(".")]))
    return mods


def head(title, desc, depth=0, extra=""):
    up = "../" * depth
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="claude:search" content="An interactive course on quantum computing and hybrid quantum machine learning, taught in three goes from foundations to research. Each module has an animated figure, a diagram, a small exact simulator to explore, a challenge, runnable Python, a quiz and a mind map. Also called a QML course or quantum machine learning tutorial.">
<meta name="description" content="{esc(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&family=Atkinson+Hyperlegible+Mono:wght@400;600&family=Atkinson+Hyperlegible+Next:wght@400;600;700&family=Noto+Naskh+Arabic:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/css/site.css?v={VER}">
<link rel="icon" href="{up}assets/img/icon.svg" type="image/svg+xml">
<script src="{up}assets/js/icons.js?v={VER}"></script>
{extra}</head>
"""


def topbar(depth, current, bodyattr=""):
    up = "../" * depth
    items = [("go1.html", "Foundations"), ("go2.html", "Build and Implement"), ("go3.html", "Research Frontier"), ("field-guide.html", "Field guide"), ("models.html", "Model atlas"), ("concepts.html", "Concepts"), ("causal-loops.html", "Causal loops"), ("spiral.html", "Concept spiral"), ("questions.html", "Questions"), ("papers.html", "Paper studies"), ("toolkit.html", "Toolkit"), ("glossary.html", "Glossary")]
    nav = "".join(f'<a href="{up}{h}"{" aria-current=page" if h == current else ""}>{t}</a>' for h, t in items)
    dots = "".join(f'<i class="c-{s}"></i>' for s in SYS)
    return f"""<body{bodyattr}>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="{up}index.html"><span class="dots" aria-hidden="true">{dots}</span>Quantum computing and hybrid QML in three goes</a>
<nav class="nav" aria-label="Main">{nav}<button class="iconbtn" id="theme" type="button" aria-label="Switch between light and dark theme">Light / dark</button></nav>
</div></header>
"""


def foot(depth, scripts=True):
    up = "../" * depth
    s = f'<script src="{up}assets/js/diagrams.js?v={VER}"></script><script src="{up}assets/js/core.js?v={VER}"></script><script src="{up}assets/js/widgets.js?v={VER}"></script><script src="{up}assets/js/widgets2.js?v={VER}"></script><script src="{up}assets/js/site.js?v={VER}"></script><script src="{up}assets/js/challenges.js?v={VER}"></script>' if scripts else ""
    return f"""<footer class="site"><div class="wrap">An open course on quantum computing and hybrid quantum machine learning, taught in three goes. Methods follow the cited literature. Explorers and labs are exact small-scale simulations or rules of thumb with illustrative numbers; they teach the ideas and are not hardware results. Status of the field as of December 2026; independent teaching material by Syed Masiur Rahman (KFUPM), built in the same way as the GCAM, Crowd Dynamics and Physical AI courses.</div></footer>
{s}
</body></html>"""


def sysdots(systems):
    return '<span class="sysdots" aria-hidden="true">' + "".join(f'<i class="c-{s}"></i>' for s in systems) + "</span>"


def chips(systems):
    return "".join(f'<span class="sys-chip"><i class="c-{s}"></i>{SYSNAME[s]}</span>' for s in systems)


def module_list(mods, depth=0):
    up = "../" * depth
    out = ['<ol class="mlist">']
    for m in mods:
        out.append(f'<li><a href="{up}modules/{m["slug"]}.html"><span class="num">{m["id"]}</span>'
                   f'<span><span class="t">{esc(m["title"])}</span>{sysdots(m["systems"])}<span class="state" data-progress-for="{m["id"]}" aria-hidden="true"></span>'
                   f'<span class="d">{esc(m["summary"])}</span></span><span class="meta">{m["minutes"]} min<br>{esc(m["tag"])}</span></a></li>')
    out.append("</ol>")
    return "".join(out)


def code_html(c, mid, depth=1):
    up = "../" * depth
    src = c.get("source")
    if c.get("file"):
        src = open(os.path.join(ROOT, c["file"]), encoding="utf-8").read()
    runnable = c.get("runnable") and c.get("lang") == "python"
    lang = {"python": "Python", "r": "R", "xml": "XML", "bash": "Shell"}.get(c.get("lang"), c.get("lang", ""))
    btns = '<button class="btn quiet code-copy" type="button">Copy</button>'
    if c.get("file"): btns += f'<a class="btn quiet" href="{up}{c["file"]}" download>Download</a>'
    if runnable:
        btns = '<button class="btn code-run" type="button">Run in browser</button><button class="btn quiet code-reset" type="button">Reset</button>' + btns
        body = f'<textarea spellcheck="false" aria-label="Editable Python code">{esc(src)}</textarea>'
    else:
        body = f"<pre><code>{esc(src)}</code></pre>"
    exp = f'<div class="expected"><p class="small muted" style="margin:0 0 4px">Expected output</p><pre>{esc(c["expected"])}</pre></div>' if c.get("expected") else ""
    runs = '<span class="runs">Runs in your browser</span>' if runnable else ""
    return (f'<div class="codeblock" data-module="{mid}"><div class="codehead"><b>{esc(c["title"])}</b><span class="lang">{lang}</span>{runs}{btns}</div>'
            f'{body}<div class="explain-code">{c.get("explain", "")}</div>{exp}<div class="code-out" hidden aria-live="polite"></div></div>')


def module_page(m, prev, nxt, diagrams):
    mid, depth, g = m["id"], 1, m["go"]
    L = LABELS[g]
    diagrams[f"m{mid}"] = m["diagram"]
    toc, body = [], []

    def sec(anchor, title, content):
        toc.append(f'<li><a href="#{anchor}">{esc(title)}</a></li>')
        body.append(f'<section id="{anchor}"><h2>{esc(title)}</h2>{content}</section>')

    narr = (f'<div class="narration" data-module="{mid}"><div class="narr-bar"><button class="btn narr-play" type="button">Listen</button>'
            f'<button class="btn quiet narr-stop" type="button">Stop</button><span class="muted small">Spoken overview</span>'
            f'<button class="narr-lang" type="button" data-lang="en" aria-pressed="true">English</button><button class="narr-lang" type="button" data-lang="ar" aria-pressed="false">العربية</button>'
            f'<span class="narr-status" aria-live="polite"></span></div><details><summary>Read the transcript</summary>'
            f'<p class="narr-en">{esc(m["narration_en"])}</p><p class="narr-ar" lang="ar" dir="rtl" hidden>{esc(m["narration_ar"])}</p></details></div>')
    lead = {1: "By the end you can", 2: "By the end you can", 3: "In this module you will"}[g]
    outcomes = "<ul class='outcomes'>" + "".join(f"<li>{esc(o)}</li>" for o in m["outcomes"]) + "</ul>"
    d = m["diagram"]
    blocks = {}
    blocks["overview"] = lambda: sec("start", L["overview"], f'<h3 style="margin-top:0">{lead}</h3>{outcomes}{narr}{threads_html(mid)}')
    intro = {1: "Select any box to see what it is, or play the walkthrough to see the idea unfold.",
             2: "This mechanism and the parts of the system it connects to. Select a box for detail, or play the walkthrough to follow the mechanism.",
             3: "Select a box for detail, or play the walkthrough."}[g]
    blocks["picture"] = lambda: sec("picture", L["picture"], figure_html(mid) + f'<p class="prose"><b>{esc(d.get("title", ""))}.</b> {intro}</p>'
                                    f'<div class="diagram-box"><div id="dg-{mid.replace(".", "-")}" data-diagram="m{mid}"><p class="muted">This diagram needs JavaScript. {esc(d.get("caption", ""))}</p></div></div>')

    def parts():
        if not m.get("components"): return
        rows = "".join(f'<tr><td><b>{esc(r["name"])}</b></td><td>{esc(r["purpose"])}</td><td>{esc(r["analogy"])}</td></tr>' for r in m["components"]["rows"])
        sec("parts", L["parts"], f'<p class="prose">{esc(m["components"].get("caption", ""))}</p><div class="tscroll"><table class="tbl"><thead><tr><th>Part</th><th>What it does</th><th>Think of it as</th></tr></thead><tbody>{rows}</tbody></table></div>')
    blocks["parts"] = parts

    def sections():
        callouts = m.get("callouts", [])
        for i, s in enumerate(m["sections"]):
            extra = "".join(f'<div class="callout {c["kind"]}"><h4>{esc(c["title"])}</h4>{c["html"]}</div>' for c in callouts if c["after"] == i)
            sec(f"s{i + 1}", s["heading"], f'<div class="prose">{s["html"]}</div>{extra}')
    blocks["sections"] = sections

    def explore():
        if not m.get("explorer"): return
        e = m["explorer"]
        pr = f'<div class="predict"><b>Predict first:</b> {esc(e.get("predict", ""))}</div>' if e.get("predict") else ""
        sec("explore", L["explore"], f'<div class="explorer" data-widget="{e["widget"]}" data-module="{mid}"><p class="prose">{esc(e.get("intro", ""))}</p>{pr}<div class="explorer-box"><p class="muted">This explorer needs JavaScript.</p></div></div>')
    blocks["explore"] = explore

    def challenge():
        if mid not in CH: return
        lead3 = {1: "Steer a small model to a goal. Predict first, then move the sliders until the gauge turns green, and press Check. Stars reward first-try solves.",
                 2: "The same ideas as Go 1, one level deeper: hit each target with the mechanism you just studied.",
                 3: "Research-style tasks: reproduce, calibrate or stress-test a result with a toy version of the method."}[g]
        sec("challenges", L["challenge"], f'<p class="prose">{lead3}</p><div class="challenges" data-module="{mid}"><noscript>These challenges need JavaScript.</noscript></div>'
            f'<script>window.CHALLENGES = window.CHALLENGES || {{}}; window.CHALLENGES[{json.dumps(mid)}] = {json.dumps(CH[mid], ensure_ascii=False)};</script>')
    blocks["challenge"] = challenge

    def code():
        if not m.get("code"): return
        lead2 = {1: "A few lines of Python that do the arithmetic above. Press Run: nothing to install.",
                 2: "Examples marked 'Runs in your browser' run here; edit a number and run again. The R version is identical; download it for RStudio.",
                 3: "Code from the Go 3 research kit. Python marked 'Runs in your browser' runs here; the longer scripts are for your own machine."}[g]
        sec("code", L["code"], f'<p class="prose">{lead2}</p>' + "".join(code_html(c, mid) for c in m["code"]))
    blocks["code"] = code
    def mmap():
        tip = {1: "The whole module on one zooming map. Use it to preview before reading, or to recall afterwards with Test yourself.",
               2: "Each branch is a section of this module; each box an idea to recall. Try Test yourself before the quiz.",
               3: "A map of the research module: each branch a section, each box a point to be able to defend."}[g]
        sec("mindmap", "Mind map", f'<p class="prose">{tip}</p>' + mm_markup(f"m{mid}", "", embed=True, label=f"Mind map of module {mid}"))
    blocks["mindmap"] = mmap
    def take():
        st = next((x for x in PALACE[g]["stations"] if x[0] == mid), None)
        box = (f'<div class="callout try remember"><h4>Remember it: memory palace, {esc(PALACE[g]["place"].lower())} · {esc(st[1].lower())}</h4>'
               f'<p>{esc(st[2])}</p><p class="small">Picture the scene for ten seconds. Then <a href="../questions.html?m={mid}">test yourself on this module</a>, with an intuition and a memory hook for every answer, or <a href="../questions.html?go={g}&amp;view=palace">walk the whole Go {g} palace</a>.</p></div>') if st else ""
        sec("takeaways", L["take"], "<ul class='takeaways'>" + "".join(f"<li>{esc(t)}</li>" for t in m["takeaways"]) + "</ul>" + box)
    blocks["take"] = take

    def quiz():
        qs = []
        for i, q in enumerate(m["quiz"]):
            opts = "".join(f'<button class="opt" type="button">{esc(o)}</button>' for o in q["options"])
            qs.append(f'<div class="q" data-answer="{q["answer"]}"><p>{i + 1}. {esc(q["q"])}</p><div class="opts">{opts}</div><p class="fb" hidden><b class="verdict"></b>{esc(q["explain"])}</p></div>')
        sec("check", L["quiz"], f'<div class="quiz" data-module="{mid}">{"".join(qs)}<p class="quiz-result" hidden aria-live="polite"></p><button class="btn quiet quiz-again" type="button">Try the questions again</button></div><p class="prose">More practice: <a href="../questions.html?m={mid}">{sum(1 for q in QB if q[0] == mid)} short-answer questions with model answers</a> for this module in the question bank.</p>')
    blocks["quiz"] = quiz

    def more():
        words = "<dl class='glist'>" + "".join(f'<div class="gterm"><dt>{esc(x["term"])}</dt><dd>{esc(x["def"])}</dd></div>' for x in m["glossary"]) + "</dl>"
        res = "<ul class='reslist'>" + "".join(f'<li><a href="{esc(r["url"])}" target="_blank" rel="noopener">{esc(r["title"])}</a><span class="why">{esc(r["why"])}</span></li>' for r in m["resources"]) + "</ul>"
        dls = ("<h3>Downloads</h3><div class='dl'>" + "".join(f'<a class="btn quiet" href="../{esc(x["path"])}">{esc(x["label"])}</a>' for x in m["downloads"]) + "</div>") if m.get("downloads") else ""
        sec("more", L["more"], f"<h3 style='margin-top:0'>New words</h3>{words}<h3>Read further</h3>{res}{dls}")
    blocks["more"] = more
    for k in ORDER[g]: blocks[k]()

    pager = '<nav class="pager" aria-label="Module navigation">'
    pager += f'<a href="{prev["slug"]}.html"><span class="dir">Previous</span>{prev["id"]} {esc(prev["title"])}</a>' if prev else f'<a href="../go{g}.html"><span class="dir">Back to</span>Go {g}: {esc(GO[g]["name"])}</a>'
    pager += f'<a class="next" href="{nxt["slug"]}.html"><span class="dir">Next</span>{nxt["id"]} {esc(nxt["title"])}</a>' if nxt else f'<a class="next" href="../go{g}.html#exit"><span class="dir">End of Go {g}</span>Take the exit check</a>'
    pager += "</nav>"
    page = head(f'{mid} {m["title"]} · {SITE}', m["summary"], depth) + topbar(depth, f"go{g}.html", f' data-module="{mid}" data-go="{g}"')
    page += f"""<main id="main" class="wrap">
<p class="crumbs"><a href="../index.html">Home</a> / <a href="../go{g}.html">Go {g}: {esc(GO[g]["name"])}</a> / Module {mid}</p>
<header class="mhead go{g}"><p class="eyebrow"><span class="golevel">Go {g} · {GO[g]["depth"]}</span> Module {mid}, {m["minutes"]} minutes, {esc(m["tag"].lower())}</p><h1>{esc(m["title"])}</h1><p class="summary">{esc(m["summary"])}</p><div>{chips(m["systems"])}</div></header>
<div class="mlayout"><nav class="outline" aria-label="On this page"><p>On this page</p><ol>{"".join(toc)}</ol><p><a href="#mindmap">This module's mind map</a><br><a href="../mindmap-go{g}.html">Go {g} mind map</a></p></nav>
<div class="mmain">{"".join(body)}
<div class="done-row"><button class="btn" id="mark-done" type="button" aria-pressed="false">Mark this module as studied</button><span class="muted small">Saved in this browser only.</span></div>
{pager}</div></div></main>
""" + mm_script(f"m{mid}", module_mindmap_data(m), depth) + foot(depth)
    return page


# ------------------------------------------------------------------ the hybrid quantum system, seen at three depths
def node(id, label, sub, x, y, sys, d1, d2, d3, w=200):
    return {"id": id, "label": label, "sub": sub, "x": x, "y": y, "w": w, "h": 64, "sys": cm(sys), "detail": {"1": d1, "2": d2, "3": d3}}


HERO = {
    "title": "Quantum computing and hybrid quantum machine learning", "caption": "Qubits and gates make circuits; data and a classical optimiser turn a circuit into a model; noise limits its size; evidence decides what it is good for.",
    "nodes": [
        node("qb", "Qubits", "superposition, entanglement", 140, 90, "quantum",
             "The unit of quantum information. Its state is a blend of 0 and 1; several qubits share one joint state of 2ⁿ amplitudes.",
             "Stored in a simulator as an array of 2ⁿ complex numbers; on hardware as superconducting circuits, trapped ions, neutral atoms or photons.",
             "Research angle: a few hundred physical qubits today; tens of error-corrected logical qubits demonstrated; what are the first logical qubits best used for?"),
        node("dat", "Data", "features, labels, problems", 140, 260, "data",
             "Numbers describing a task: sensor readings, a graph to cut, a molecule.",
             "Enter the circuit as rotation angles. The encoding fixes which functions the model can express (a Fourier series).",
             "Research angle: which data have structure a quantum model can use and a classical one cannot? Quantum-generated data are the clearest case."),
        node("opt", "Classical optimiser", "loss, gradients, updates", 140, 430, "learn",
             "An ordinary program that adjusts the circuit's angles to lower a loss.",
             "Parameter-shift gradients (two circuits per parameter), Adam or SPSA; everything paid for in shots.",
             "Research angle: quantum training has no cheap backpropagation; classical training with quantum deployment is one way round."),
        node("ckt", "Parameterised circuit", "gates with tunable angles", 450, 260, "circuit",
             "A short sequence of gates. Some carry the data, some carry trainable angles, and a measurement gives the output.",
             "Variational classifiers, kernels, VQE, QAOA, Born machines and reservoirs are all built from it.",
             "Research angle: circuits that are trainable are often classically simulable; finding the exceptions is the central problem."),
        node("nz", "Noise", "errors in every gate", 450, 440, "noise",
             "Real gates fail now and then, so long circuits give random answers.",
             "Fidelity ≈ (1 − p)^gates. Error mitigation trades shots for accuracy; error correction trades qubits for reliability.",
             "Research angle: below-threshold error correction is demonstrated; overheads and early fault-tolerant algorithms are the frontier."),
        node("mdl", "Hybrid model", "quantum evaluates, classical decides", 760, 160, "learn",
             "A model in which a classical computer trains and uses a small quantum circuit.",
             "Evaluate on held-out data, against tuned classical baselines, with an ablation of the quantum part.",
             "Research angle: no advantage on ordinary data so far; sampling, quantum data and structured problems are the promising areas."),
        node("app", "Applications", "materials, optimisation, learning", 760, 360, "apply",
             "Simulating molecules and materials, optimisation, and machine learning.",
             "Energy materials via VQE and phase estimation; routing and charging as QUBOs; forecasting with reservoirs; scenario sampling with Born machines.",
             "Research angle for transport and sustainability: battery and catalyst chemistry has the firmest case; optimisation and forecasting need strong baselines.")],
    "edges": [
        {"from": "qb", "to": "ckt", "label": "act on"}, {"from": "dat", "to": "ckt", "label": "encoded as angles"}, {"from": "opt", "to": "ckt", "label": "tunes"},
        {"from": "ckt", "to": "mdl", "label": "measured outputs"}, {"from": "mdl", "to": "app", "label": "used for"}, {"from": "nz", "to": "ckt", "label": "limits depth", "sys": "climate"},
        {"from": "mdl", "to": "opt", "label": "loss", "sys": "economy"}],
    "tour": [
        {"focus": ["qb", "dat", "opt"], "text": "Three ingredients: qubits, data, and a classical optimiser."},
        {"focus": ["ckt"], "edges": [["qb", "ckt"], ["dat", "ckt"], ["opt", "ckt"]], "text": "They meet in a parameterised circuit: gates on qubits, data as angles, more angles to train."},
        {"focus": ["mdl"], "edges": [["ckt", "mdl"], ["mdl", "opt"]], "text": "Measuring the circuit gives the model's output; the loss goes back to the optimiser. That is the hybrid loop."},
        {"focus": ["nz"], "edges": [["nz", "ckt"]], "text": "Noise limits how large the circuit can be."},
        {"focus": ["app"], "edges": [["mdl", "app"]], "text": "Applications: materials, optimisation and learning, each judged against classical methods."}]}


# ------------------------------------------------------------------ zooming mind maps (Prezi-style)
def short(t, n=46):
    t = re.sub(r"<[^>]+>", "", t).strip()
    return t if len(t) <= n else t[:n - 1].rsplit(" ", 1)[0] + "…"


def mindmap_data(g, mods):
    return {"title": f"Go {g}: {GO[g]['name']}", "center": f"Go {g}", "subtitle": GO[g]["name"], "promise": GO[g]["promise"],
            "branches": [{"id": m["id"], "title": m["title"], "sys": m["systems"][0], "href": f"modules/{m['slug']}.html", "summary": m["summary"], "hrefLabel": f"Open module {m['id']}",
                          "img": f"assets/img/fig/m{m['id']}.svg" if os.path.exists(os.path.join(FIGDIR, f"m{m['id']}.svg")) else None,
                          "leaves": [b[0] for b in __import__("mindmaps").MM[m["id"]]][:6], "notes": m["takeaways"][:4]} for m in mods]}


MM_HELP = "Press Start, then Next (or the arrow keys) to zoom into each branch. Select any box to zoom to it, and any idea for its explanation. Scroll or pinch to zoom, drag to move, F for full screen. Test yourself hides the ideas until you select them."


def mm_markup(key, title_html, extra_btn="", embed=False, label="Zooming mind map"):
    return f"""<div class="mm{' embed' if embed else ''}" data-mm="{key}">
<div class="mm-bar{'' if embed else ' wrap'}"><div>{title_html}<p class="muted small">{MM_HELP}</p></div>
<div class="btnrow"><button class="btn mm-start" type="button">Start</button><button class="btn quiet mm-prev" type="button">Back</button><button class="btn quiet mm-next" type="button">Next</button><button class="btn quiet mm-all" type="button">Whole map</button><button class="btn quiet mm-recall" type="button" aria-pressed="false">Test yourself</button><button class="btn quiet mm-full" type="button">Full screen</button>{extra_btn}</div></div>
<div class="mm-stage" tabindex="0" aria-label="{esc(label)}"><svg class="mm-svg" role="img" aria-label="{esc(label)}"></svg>
<aside class="mm-notes" aria-live="polite"></aside><p class="mm-step"></p></div></div>"""


def mm_script(key, data, depth):
    up = "../" * depth
    return f'<script>window.MINDMAPS = window.MINDMAPS || {{}}; window.MINDMAPS[{json.dumps(key)}] = {json.dumps(data, ensure_ascii=False)};</script><script src="{up}assets/js/mindmap.js?v={VER}"></script>'


def module_mindmap_data(m):
    from mindmaps import MM
    branches = []
    for i, (title, sysk, summary, leaves) in enumerate(MM[m["id"]]):
        fig = f"../assets/img/fig/m{m['id']}.svg" if os.path.exists(os.path.join(FIGDIR, f"m{m['id']}.svg")) else None
        branches.append({"id": str(i + 1), "title": title, "sys": cm(sysk) if sysk else m["systems"][0], "href": f"#s{i + 1}", "img": fig,
                         "hrefLabel": "Read this section: " + re.sub(r"<[^>]+>", "", m["sections"][i]["heading"]),
                         "summary": summary, "leaves": [dict({"t": t, "n": n}, **({"i": leaf_icon(t + " " + n)} if leaf_icon(t + " " + n) else {})) for t, n in leaves]})
    return {"title": f"Module {m['id']}: {m['title']}", "center": m["title"], "subtitle": f"Go {m['go']} · Module {m['id']}", "icon": SYSICON.get(m["systems"][0], "globe"),
            "promise": m["summary"], "branches": branches}


def mindmap_page(g, data):
    page = head(f"Go {g} mind map · {SITE}", f"Zooming mind map of Go {g}: {GO[g]['name']}", 0) + topbar(0, f"go{g}.html", ' class="mm-page"')
    page += f"""<main id="main" class="mm-main">
{mm_markup(f"go{g}", f'<h1 class="mm-title">Go {g} mind map</h1>', f'<a class="btn quiet" href="downloads/mindmaps/Go{g}-mind-map-path.pdf">PDF (for Prezi import)</a>', label=f"Mind map of Go {g}")}
</main>
{mm_script(f"go{g}", data, 0)}
""" + foot(0)
    return page


# ------------------------------------------------------------------ question bank
def questions_page(mods):
    import csv
    titles = {m["id"]: m["title"] for m in mods}
    slugs = {m["id"]: m["slug"] for m in mods}
    seen = {}
    data = []
    for i, (m, k, q, a) in enumerate(QB):
        j = seen.get(m, 0); seen[m] = j + 1
        it, hk = QH[m][j]
        data.append({"i": i, "m": m, "g": int(m.split(".")[0]), "k": k, "q": q, "a": a, "it": it, "hk": hk})
    os.makedirs(os.path.join(ROOT, "downloads"), exist_ok=True)
    with open(os.path.join(ROOT, "downloads", "QML-question-bank.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["number", "go", "module", "module title", "kind", "question", "model answer", "intuition", "memory hook"])
        for d in data: w.writerow([d["i"] + 1, d["g"], d["m"], titles[d["m"]], d["k"], d["q"], d["a"], d["it"], d["hk"]])
    counts = {g: sum(1 for d in data if d["g"] == g) for g in (1, 2, 3)}
    modopts = "".join(f'<option value="{m["id"]}" data-go="{m["go"]}">{m["id"]} {esc(m["title"])}</option>' for m in mods)
    gobtns = '<button class="narr-lang qb-go" type="button" data-go="0" aria-pressed="true">All goes</button>' + "".join(
        f'<button class="narr-lang qb-go" type="button" data-go="{g}" aria-pressed="false">Go {g} · {esc(GO[g]["short"])} ({counts[g]})</button>' for g in (1, 2, 3))
    kinds = "".join(f'<label class="qb-kind"><input type="checkbox" value="{k}" checked> {k}</label>' for k in ("Recall", "Explain", "Calculate", "Apply"))
    meta = {"titles": titles, "slugs": slugs, "goes": {g: GO[g]["name"] for g in (1, 2, 3)}}
    page = head(f"Question bank · {SITE}", f"{len(data)} short-answer questions with model answers across the three goes of the quantum computing and hybrid QML course.", 0) + topbar(0, "questions.html")
    page += f"""<main id="main" class="wrap qb">
<header class="gohead"><p class="eyebrow">Practice</p><h1>Question bank</h1>
<p class="summary">{len(data)} short-answer questions with model answers, covering every module of the three goes: {counts[1]} for Go 1, {counts[2]} for Go 2 and {counts[3]} for Go 3. Answer in your own words first, then reveal the model answer with its intuition and a memory hook, and mark how you did. Marked questions come back on a spaced-repetition schedule; your marks are saved in this browser.</p>
<div class="cta"><a class="btn quiet" href="downloads/QML-question-bank.csv">Download all questions (CSV)</a><button class="btn quiet qb-print" type="button">Print with answers</button></div></header>
<details class="qb-howto"><summary><b>How to make it stick:</b> six memory techniques built into this page</summary>
<div class="qb-howto-grid">
<div><h3>1. Retrieve before you read</h3><p>Answer from memory first, aloud or with <i>Write my answer first</i>. Struggling to recall is what strengthens memory; rereading feels productive but fades fast.</p></div>
<div><h3>2. Space it out</h3><p>Mark each question honestly. <i>I knew it</i> sends it away for longer (1, 3, 7, 14, then 30 days); <i>Review again</i> brings it back tomorrow. Choose <i>Due for review</i> to see only what is due today.</p></div>
<div><h3>3. Understand the why</h3><p>Every answer comes with an <b>intuition</b>: one line on why it must be so. A fact you can rebuild from a reason is a fact you cannot lose.</p></div>
<div><h3>4. Picture it</h3><p>Every answer also has a <b>memory hook</b>, a vivid and slightly absurd image. Strange pictures stick; dry sentences slide off. Use <i>Hint</i> to see the hook as a cue before the answer.</p></div>
<div><h3>5. Place it</h3><p>The <b>memory palace</b> view parks each module in a room of a place you know. Walk the route in your head and each room hands you its module.</p></div>
<div><h3>6. Mix it up</h3><p><i>Shuffle</i> across modules and goes. Mixing topics forces you to decide which idea applies, which is exactly what an exam or a research problem asks of you.</p></div>
</div></details>
<section class="qb-controls" aria-label="Filter questions">
<div class="btnrow" role="group" aria-label="Go">{gobtns}</div>
<div class="qb-row"><label>Module <select class="qb-module"><option value="">All modules</option>{modopts}</select></label>
<label>Search <input class="qb-search" type="search" placeholder="e.g. shots, kernel, plateau"></label>
<label>Show <select class="qb-status"><option value="all">All questions</option><option value="due">Due for review (spaced)</option><option value="new">Not yet marked</option><option value="review">Marked 'review again'</option><option value="known">Marked 'I knew it'</option></select></label></div>
<div class="qb-row"><span class="muted small">Kind:</span>{kinds}</div>
<div class="qb-row"><div class="btnrow" role="group" aria-label="View"><button class="narr-lang qb-view" type="button" data-view="list" aria-pressed="true">List</button><button class="narr-lang qb-view" type="button" data-view="cards" aria-pressed="false">Flashcards</button><button class="narr-lang qb-view" type="button" data-view="palace" aria-pressed="false">Memory palace</button></div>
<button class="btn quiet qb-shuffle" type="button">Shuffle</button><button class="btn quiet qb-expand" type="button">Reveal all answers</button><button class="btn quiet qb-reset" type="button">Clear my marks</button></div>
<p class="qb-summary" aria-live="polite"></p><div class="qb-bar" aria-hidden="true"><span class="qb-bar-known"></span><span class="qb-bar-review"></span></div>
</section>
<section class="qb-list" aria-label="Questions"></section>
<section class="qb-cards" hidden aria-label="Flashcards"></section>
<section class="qb-palace" hidden aria-label="Memory palace"></section>
<noscript><p>This page needs JavaScript; the <a href="downloads/QML-question-bank.csv">CSV</a> has every question and answer.</p></noscript>
</main>
<script>window.QBANK = {json.dumps(data, ensure_ascii=False)}; window.QBMETA = {json.dumps(meta, ensure_ascii=False)}; window.QBPALACE = {json.dumps(PALACE, ensure_ascii=False)};</script>
<script src="assets/js/qbank.js?v={VER}"></script>
""" + foot(0)
    return page


# ------------------------------------------------------------------ build
def build():
    mods = load()
    SLUGS.update({m["id"]: m["slug"] for m in mods})
    open(os.path.join(ROOT, "assets/js/icons.js"), "w").write("window.GCAM_ICONS = " + json.dumps(ICONS) + ";\n")
    os.makedirs(os.path.join(ROOT, "modules"), exist_ok=True)
    for f in glob.glob(os.path.join(ROOT, "modules", "*.html")): os.remove(f)
    diagrams = {"hero": HERO}
    for i, m in enumerate(mods):
        same = [x for x in mods if x["go"] == m["go"]]
        j = same.index(m)
        open(os.path.join(ROOT, "modules", m["slug"] + ".html"), "w").write(module_page(m, same[j - 1] if j else None, same[j + 1] if j + 1 < len(same) else None, diagrams))
    open(os.path.join(ROOT, "questions.html"), "w").write(questions_page(mods))
    open(os.path.join(ROOT, "assets/js/diagrams.js"), "w").write("window.GCAM_DIAGRAMS = " + json.dumps(diagrams, ensure_ascii=False) + ";\n")
    for f in ("progress.html", "labs.html", "resources.html", "downloads.html"):
        p = os.path.join(ROOT, f)
        if os.path.exists(p): os.remove(p)

    ncode = sum(len(m.get("code", [])) for m in mods); nrun = sum(1 for m in mods for c in m.get("code", []) if c.get("runnable"))
    terms = {}
    for m in mods:
        for x in m["glossary"]: terms.setdefault(x["term"].strip(), (x["def"], m))

    # ---- home
    bands = []
    for g in (1, 2, 3):
        ms = [m for m in mods if m["go"] == g]
        hrs = round(sum(m["minutes"] for m in ms) / 60, 1) if ms else 0
        bands.append(f"""<a class="goband go{g}" href="go{g}.html"><span class="gb-n">Go {g}</span><span class="gb-body"><span class="gb-depth">{GO[g]["depth"]}</span>
<span class="gb-name">{esc(GO[g]["name"])}</span><span class="gb-promise">{esc(GO[g]["promise"])}</span>
<span class="gb-meta">{(str(len(ms)) + " modules · about " + str(hrs) + " hours") if ms else "Modules being added"} · you need: {esc(GO[g]["need"].split(".")[0].lower())}</span></span></a>""")
    idx = head(f"{SITE}: learn quantum computing and hybrid quantum machine learning", "Learn quantum computing and hybrid quantum machine learning three times, each time deeper: the foundations, how to build the models, and the research frontier.", 0) + topbar(0, "index.html")
    idx += f"""<main id="main">
<section class="hero3"><div class="wrap">
<h1>Learn quantum computing and hybrid quantum machine learning three times, each time deeper</h1>
<p class="lede">A quantum computer computes with qubits that superpose, interfere and entangle. A hybrid model lets a classical computer train a small quantum circuit. You will meet both three times: first as pictures and simulators, then as models you build step by step in Python, then as research: what is proven, what is hoped for, and how to design an honest study, with transport, energy and sustainability as the lens.</p>
<div class="gobands">{"".join(bands)}</div>
</div></section>
<section class="section"><div class="wrap">
<h2>The same system, three depths</h2>
<p class="prose muted">Every go covers the whole system. Choose a depth and select any part of it to see how the course treats it at that level.</p>
<div class="levels"><div class="btnrow" role="group" aria-label="Choose a depth">
<button class="narr-lang lv" type="button" data-level="1" aria-pressed="true" data-blurb="Go 1: what each part is and why it matters.">Go 1 · Foundations</button>
<button class="narr-lang lv" type="button" data-level="2" aria-pressed="false" data-blurb="Go 2: the rule or model each part follows, and what it feeds into.">Go 2 · Build and Implement</button>
<button class="narr-lang lv" type="button" data-level="3" aria-pressed="false" data-blurb="Go 3: what a researcher asks, measures or doubts about this part.">Go 3 · Research Frontier</button></div>
<p class="lv-blurb muted">Go 1: what each part is and why it matters.</p>
<div class="diagram-box"><div id="dg-hero" data-diagram="hero" data-intro="1" data-level="1" data-hint="Select a part of the system."><p class="muted">Qubits, data, a classical optimiser, a parameterised circuit, noise, the hybrid model and its applications, linked.</p></div></div></div>
</div></section>
<section class="section"><div class="wrap"><h2>How the goes fit together</h2>
<div class="cols3">
<div><h3>Start where you are</h3><p>Each go opens with a three-question check. If you already know the answers, skip ahead. Each go closes with an exit check: tick off what you can do before moving on.</p></div>
<div><h3>Each go works differently</h3><p>Go 1 is pictures, animations and predict-then-check simulators. Go 2 is step-by-step builds with Python that runs in your browser. Go 3 is a research brief for each frontier topic, with a lab and open questions.</p></div>
<div><h3>Real science, honest scale</h3><p>Every explorer is an exact simulation of a few qubits, or a clearly labelled rule of thumb. Methods come from the cited papers. The course says plainly where quantum advantage is proven and where it is not.</p></div></div>
<p style="margin-top:18px"><a href="field-guide.html">Field guide 2026: how big, which trends, which models</a> · <a href="models.html">Model atlas: {len(MODELS)} families of quantum and hybrid models</a> · <a href="concepts.html">Concept atlas: {sum(len(g["items"]) for g in CGROUPS)} ideas with equations and calculators</a> · <a href="causal-loops.html">Causal loop atlas</a> · <a href="papers.html">Paper studies: {len(PAPERS)} landmark papers</a> · <a href="spiral.html">Concept spiral: {len(THREADS)} ideas traced through all three goes</a> · <a href="mindmap-go1.html">Go 1 mind map</a> · <a href="mindmap-go2.html">Go 2 mind map</a> · <a href="mindmap-go3.html">Go 3 mind map</a> · <a href="toolkit.html">Toolkit: {ncode} code examples, handbooks and slides</a> · <a href="glossary.html">Glossary: {len(terms)} terms</a></p>
</div></section>
</main>
""" + foot(0)
    open(os.path.join(ROOT, "index.html"), "w").write(idx)

    # ---- go landing pages
    for g in (1, 2, 3):
        ms = [m for m in mods if m["go"] == g]
        info = GO[g]
        def rot(opts, a, i):
            k = (i * 2 + g) % len(opts)
            o = opts[k:] + opts[:k]
            return o, (a - k) % len(opts)
        eq = ""
        for i, (q, opts, a, ex) in enumerate(info["entry"]):
            opts, a = rot(opts, a, i)
            eq += f'<div class="q" data-answer="{a}"><p>{i + 1}. {esc(q)}</p><div class="opts">' + "".join(f'<button class="opt" type="button">{esc(o)}</button>' for o in opts) + f'</div><p class="fb" hidden><b class="verdict"></b>{esc(ex)}</p></div>'

        seen, res = set(), []
        for m in ms:
            for r in m["resources"]:
                if r["url"] in seen: continue
                seen.add(r["url"]); res.append(f'<li><a href="{esc(r["url"])}" target="_blank" rel="noopener">{esc(r["title"])}</a><span class="why">{esc(r["why"])} <span class="muted">· module {m["id"]}</span></span></li>')
        mats = [f'<a class="btn" href="{info["handbook"]}">Go {g} handbook (PDF)</a>', f'<a class="btn quiet" href="mindmap-go{g}.html">Zooming mind map</a>', f'<a class="btn quiet" href="questions.html?go={g}">Question bank ({sum(1 for q in QB if q[0].startswith(str(g) + "."))} questions)</a>']
        if info["kit"]: mats.append(f'<a class="btn quiet" href="{info["kit"]}">Go {g} code kit (zip)</a>')
        if g >= 2: mats.append('<a class="btn quiet" href="models.html">Model atlas</a>')
        if g == 3: mats.append('<a class="btn quiet" href="field-guide.html">Field guide 2026</a>')
        mats.append('<a class="btn quiet" href="concepts.html">Concept atlas</a>')
        mats.append('<a class="btn quiet" href="spiral.html">Concept spiral</a>')
        prev_go = f'<a href="go{g - 1}.html">Go {g - 1}</a>' if g > 1 else ""
        nxt = f'<a class="btn" href="go{g + 1}.html">Go on to Go {g + 1}: {esc(GO[g + 1]["name"])}</a>' if g < 3 else '<a class="btn" href="toolkit.html">Start your project with the toolkit</a>'
        skip = f'All three right? You could <a href="go{g + 1}.html">skip ahead to Go {g + 1}</a>, or use this go as revision.' if g < 3 else "All three right? You are ready for the research modules."
        exitl = "".join(f'<li><label><input type="checkbox"> {esc(x)}</label></li>' for x in info["exit"])
        first = ms[0]["slug"] if ms else ""
        page = head(f"Go {g}: {info['name']} · {SITE}", info["promise"], 0) + topbar(0, f"go{g}.html", f' data-go="{g}"')
        page += f"""<main id="main" class="wrap">
<header class="gohead go{g}"><p class="eyebrow"><span class="golevel">Go {g} · {info["depth"]}</span></p><h1>{esc(info["name"])}</h1><p class="summary">{esc(info["promise"])}</p>
<div class="cta">{"<a class='btn' href='modules/" + first + ".html'>Start module " + str(g) + ".1</a>" if first else ""}{"".join(mats)}</div></header>
<div class="go-grid">
<section><h2>Is this go for you?</h2><p class="prose"><b>You need:</b> {esc(info["need"])}</p><p class="prose"><b>How it works:</b> {esc(info["style"])}</p>
<h3>Quick entry check</h3><div class="quiz" data-module="go{g}-entry">{eq}<p class="quiz-result" hidden aria-live="polite"></p></div><p class="small muted">{skip} {("Not sure? Revisit " + prev_go + ".") if prev_go else ""}</p></section>
<section><h2>What you will produce</h2><ul class="prose">{"".join(f"<li>{esc(x)}</li>" for x in info["produce"])}</ul>
<h2>The path</h2>{module_list(ms)}</section></div>
<section id="exit"><h2>Exit check</h2><p class="prose muted">Tick each statement you can honestly say. Your ticks are saved in this browser.</p>
<ul class="exitcheck checklist" data-key="go{g}-exit">{exitl}</ul><p class="exit-msg muted"></p><div class="cta">{nxt}</div></section>
<section><h2>Readings and tools for Go {g}</h2><ul class="reslist">{"".join(res)}</ul></section>
</main>""" + foot(0)
        open(os.path.join(ROOT, f"go{g}.html"), "w").write(page)
        open(os.path.join(ROOT, f"mindmap-go{g}.html"), "w").write(mindmap_page(g, mindmap_data(g, ms)))

    # ---- toolkit (code, handbooks, kits, slides, tools, progress)
    rows = []
    for m in mods:
        for c in m.get("code", []):
            run = c.get("runnable") and c.get("lang") == "python"
            tags = f'go{m["go"]} {c.get("lang", "")} {"browser" if run else "local"}'
            where = '<span class="runs">Runs in your browser</span>' if run else ("Download" if c.get("file") else "Copy from the page")
            fl = f' · <a href="{esc(c["file"])}" download>file</a>' if c.get("file") else ""
            rows.append(f'<tr class="labrow" data-tags="{tags}"><td>Go {m["go"]} · {m["id"]}</td><td><a href="modules/{m["slug"]}.html#code">{esc(c["title"])}</a>{fl}</td><td>{ {"python": "Python", "r": "R", "xml": "XML", "bash": "Shell"}.get(c.get("lang"), c.get("lang"))}</td><td>{where}</td></tr>')
    flt = "".join(f'<button class="lab-filter" type="button" data-filter="{f}" aria-pressed="{"true" if f == "all" else "false"}">{t}</button>' for f, t in [("all", "All"), ("go1", "Go 1"), ("go2", "Go 2"), ("go3", "Go 3"), ("browser", "Runs in browser"), ("python", "Python")])

    def size(p):
        try: return f'{os.path.getsize(os.path.join(ROOT, p)) / 1e6:.1f} MB'
        except OSError: return ""

    def item(p, t, d):
        return f'<li><a href="{p}">{esc(t)}</a> <span class="muted small">{size(p)}</span><span class="why">{esc(d)}</span></li>' if os.path.exists(os.path.join(ROOT, p)) else ""
    hand = "".join([item("study-guide/index.html", "Quantum and hybrid QML from zero: study guide (web page)", "One beginner guide built from all course materials; Markdown copies of the concept and loop atlases sit beside it."),
                    item(GO[1]["handbook"], "Go 1 handbook: Foundations", "Every Go 1 module in print: worked numbers, memory scenes, quizzes and a cheat sheet."),
                    item(GO[2]["handbook"], "Go 2 handbook: Build and Implement", "Step-by-step builds: simulator, encodings, classifier, gradients, kernels, VQE, QAOA and trainability, with the code."),
                    item(GO[3]["handbook"], "Go 3 handbook: Research Frontier", "Research briefs: state of the field, benchmarking, optimisation, mobility data, energy materials, generative models, error correction and study design.")])
    kits = "".join([item("downloads/go2-kit.zip", "Go 2 kit: build hybrid QML in Python", "The course simulator (qsim.py), every Go 2 browser lab as a script, and PennyLane versions of the classifier, kernel, VQE and QAOA."),
                    item("downloads/go3-research-kit.zip", "Go 3 research kit", "QUBO and QAOA for bus charging, a quantum reservoir forecaster, a Born machine, an H₂ energy curve, a proposal template and a reporting checklist.")])
    mm = "".join(item(f"downloads/mindmaps/Go{g}-mind-map-path.pdf", f"Go {g} mind map, zoom path (PDF)", "Each zoom step as a page; import into Prezi or present as is.") for g in (1, 2, 3))
    slides = "".join(item(f"downloads/slides/{os.path.basename(p)}", os.path.basename(p)[:-4].replace("-", " ").replace("Week", "Week "), "Lecture and lab slides (PDF); the editable PowerPoint has the same name.") for p in sorted(glob.glob(os.path.join(ROOT, "downloads", "slides", "*.pdf"))))
    trs = "".join(f'<tr data-id="{m["id"]}"><td>{m["id"]}</td><td><a href="modules/{m["slug"]}.html">{esc(m["title"])}</a></td>' + '<td class="k">–</td>' * 7 + "</tr>" for m in mods)
    page = head(f"Toolkit · {SITE}", "Code, handbooks, kits and tools for learning quantum computing and hybrid QML in three goes.", 0) + topbar(0, "toolkit.html")
    page += f"""<main id="main" class="wrap"><header class="page-head"><h1>Toolkit</h1><p>Everything you can run, download or install, in one place. The browser labs teach the ideas with NumPy on a tiny simulator; the libraries below scale them to real studies and real hardware.</p></header>
<h2>Code examples</h2><p class="prose muted">{ncode} examples. Python marked "Runs in your browser" runs on its module page with nothing to install.</p>
<div class="filters" role="group" aria-label="Filter code examples">{flt}</div>
<div class="tscroll"><table class="tbl"><thead><tr><th>Where</th><th>Example</th><th>Language</th><th>How to use</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<h2>Handbooks</h2><ul class="reslist">{hand}</ul>
<h2>Code kits</h2><ul class="reslist">{kits}</ul>
<h2>Mind maps</h2><ul class="reslist">{mm}<li><a href="mindmap-go1.html">Zooming mind maps in the browser</a><span class="why">Go 1, Go 2 and Go 3, presentable full screen.</span></li></ul>
<h2>Open tools and data</h2><ul class="reslist">
<li><a href="https://pennylane.ai/" target="_blank" rel="noopener">PennyLane</a><span class="why">Differentiable quantum programming for hybrid models; used by the downloadable labs (tested with version 0.45).</span></li>
<li><a href="https://quantum.cloud.ibm.com/docs" target="_blank" rel="noopener">Qiskit</a><span class="why">IBM's SDK and the route to IBM hardware, noise models and error mitigation.</span></li>
<li><a href="https://quantumai.google/cirq" target="_blank" rel="noopener">Cirq</a><span class="why">Google's circuit library, with TensorFlow Quantum for hybrid models.</span></li>
<li><a href="https://github.com/XanaduAI/qml-benchmarks" target="_blank" rel="noopener">qml-benchmarks</a><span class="why">The open benchmarking package from Bowles, Ahmed and Schuld (2024).</span></li>
<li><a href="https://mitiq.readthedocs.io/" target="_blank" rel="noopener">Mitiq</a><span class="why">Error mitigation (zero-noise extrapolation and more) for any framework.</span></li>
<li><a href="https://docs.ocean.dwavesys.com/" target="_blank" rel="noopener">D-Wave Ocean</a><span class="why">Tools for QUBO formulation and quantum annealing.</span></li>
<li><a href="https://pennylane.ai/datasets" target="_blank" rel="noopener">PennyLane Datasets</a><span class="why">Ready-made quantum chemistry and many-body datasets for QML experiments.</span></li></ul>
<h2 id="progress">Your progress</h2><p class="prose muted">Saved only in this browser on this device; nothing is sent anywhere.</p>
<p id="progress-summary" class="muted"></p><div class="meter"><i id="progress-meter" style="width:0"></i></div>
<div class="tscroll"><table class="tbl" id="progress-table"><thead><tr><th>Module</th><th>Title</th><th>Opened</th><th>Listened</th><th>Walkthrough</th><th>Explorer</th><th>Ran code</th><th>Quiz</th><th>Studied</th></tr></thead><tbody>{trs}</tbody></table></div>
<div class="btnrow"><button class="btn quiet" id="progress-export" type="button">Download my progress</button><button class="btn quiet" id="progress-reset" type="button">Clear my progress</button></div>
</main>""" + foot(0)
    open(os.path.join(ROOT, "toolkit.html"), "w").write(page)

    # ---- glossary
    gl = "".join(f'<div class="gterm"><dt>{esc(t)}</dt><dd>{esc(d)} <a class="small" href="modules/{m["slug"]}.html#more">Go {m["go"]}, module {m["id"]}</a></dd></div>' for t, (d, m) in sorted(terms.items(), key=lambda x: x[0].lower()))
    page = head(f"Glossary · {SITE}", "Plain-language glossary of quantum computing and hybrid quantum machine learning terms.", 0) + topbar(0, "glossary.html")
    page += f"""<main id="main" class="wrap"><header class="page-head"><h1>Glossary</h1><p>Every new word in the three goes, in plain language, with the module where it first appears.</p>
<input class="searchbox" id="glossary-search" type="search" placeholder="Search the glossary" aria-label="Search the glossary"><p class="small muted" id="glossary-count">{len(terms)} terms</p></header>
<dl class="glist" style="margin-top:20px">{gl}</dl></main>""" + foot(0)
    open(os.path.join(ROOT, "glossary.html"), "w").write(page)
    open(os.path.join(ROOT, "models.html"), "w").write(models_page(mods))
    open(os.path.join(ROOT, "spiral.html"), "w").write(spiral_page(mods))
    os.makedirs(os.path.join(ROOT, "study-guide"), exist_ok=True); os.makedirs(os.path.join(ROOT, "decks"), exist_ok=True)
    open(os.path.join(ROOT, "concepts.html"), "w").write(concepts_page())
    open(os.path.join(ROOT, "study-guide", "QML-Concept-Atlas.md"), "w").write(concepts_markdown())
    open(os.path.join(ROOT, "causal-loops.html"), "w").write(loops_page())
    open(os.path.join(ROOT, "study-guide", "QML-Causal-Loops.md"), "w").write(loops_markdown())
    for m in CLOOPS: open(os.path.join(ROOT, "decks", f"loops-{m['key']}.html"), "w").write(loop_deck_page(m))
    open(os.path.join(ROOT, "papers.html"), "w").write(papers_page())
    open(os.path.join(ROOT, "field-guide.html"), "w").write(field_page())
    study_guide()
    print(f"built {len(mods)} modules, {ncode} code blocks ({nrun} runnable), {len(terms)} terms")




# ------------------------------------------------------------------ model atlas and concept spiral (Nov 2026)
def models_page(mods):
    tabs, panels, maps = [], [], {}
    for i, M in enumerate(MODELS):
        k = M["key"]
        tabs.append(f'<button class="narr-lang atlas-tab" type="button" data-k="{k}" aria-pressed="{"true" if i == 0 else "false"}">{icon_svg(M["icon"])}{esc(M["name"])}</button>')
        facts = "".join(f'<div><b>{esc(a)}</b>{esc(b)}</div>' for a, b in M["facts"])
        anim = open(os.path.join(FIGDIR, f"model-{k}.svg"), encoding="utf-8").read()
        disc = "".join(f"<p>{esc(x)}</p>" for x in M["discussion"])
        maps[f"model-{k}"] = {"title": M["name"], "center": M["name"], "subtitle": "Model atlas", "icon": M["icon"], "promise": M["discussion"][0],
                              "branches": [{"id": "", "title": t, "sys": cm(sy), "summary": su, "leaves": [dict({"t": a, "n": b}, **({"i": leaf_icon(a + " " + b)} if leaf_icon(a + " " + b) else {})) for a, b in lv]} for t, sy, su, lv in M["mm"]]}
        panels.append(f"""<section class="atlas-panel" data-k="{k}"{"" if i == 0 else " hidden"}><div class="atlas-card">
<p class="eyebrow">{esc(M["inst"])}</p><h2 style="margin-top:0">{esc(M["name"])}</h2><div class="atlas-facts">{facts}</div>
<h3>How it works (animation)</h3><figure class="figure-card">{anim}<figcaption><b>Watch the solution concept.</b> <span>A teaching animation of the idea, not model output.</span><button class="btn quiet fig-play" type="button">Pause animation</button></figcaption></figure>
<h3>Discussion</h3><div class="prose">{disc}</div>
<h3>Simulate it</h3><div class="explorer" data-widget="{M["widget"]}" data-module="atlas-{k}"><div class="explorer-box"><p class="muted">This simulator needs JavaScript.</p></div></div>
<h3>Mind map</h3>{mm_markup(f"model-{k}", "", embed=True, label=f"Mind map of {M['name']}")}
</div></section>""")
    cols = [a for a, _ in MODELS[0]["facts"][:4]]
    rows = "".join(f'<tr><td><b>{esc(M["name"])}</b></td>' + "".join(f"<td>{esc(dict(M['facts']).get(c, '–'))}</td>" for c in cols) + "</tr>" for M in MODELS)
    names = [M["name"] for M in MODELS]
    quiz = ""
    for j, M in enumerate(MODELS):
        opts = [j, (j + 1) % len(MODELS), (j + 3) % len(MODELS), (j + 6) % len(MODELS)]
        rot = j % 4; opts = opts[rot:] + opts[:rot]; ans = opts.index(j)
        quiz += f'<div class="q" data-answer="{ans}"><p>{j + 1}. "{esc(M["who"])}" Who am I?</p><div class="opts">' + "".join(f'<button class="opt" type="button">{esc(names[o])}</button>' for o in opts) + f'</div><p class="fb" hidden><b class="verdict"></b>It is {esc(names[j])}.</p></div>'
    page = head(f"Model atlas · {SITE}", f"{len(MODELS)} families of quantum and hybrid quantum machine learning models compared: how each works, animated, with a simulator, a mind map and a discussion.", 0) + topbar(0, "models.html")
    page += f"""<main id="main" class="wrap">
<header class="gohead go2"><p class="eyebrow"><span class="golevel">Go 2 · Build and Implement</span> Companion to Go 2 and Go 3</p><h1>Model atlas</h1>
<p class="summary">{len(MODELS)} families of quantum and hybrid quantum machine learning models, from variational classifiers to fault-tolerant algorithms. Each has an animation, a simulator you can run, a zooming mind map and a discussion of strengths and limits.</p></header>
<section><h2>All {len(MODELS)} at a glance</h2><div class="tscroll"><table class="tbl atlas-cmp"><thead><tr><th>Model family</th>{"".join(f"<th>{c}</th>" for c in cols)}</tr></thead><tbody>{rows}</tbody></table></div>
<p class="small muted">From the papers cited on each card. The simulators are small exact simulations or rules of thumb that show each idea.</p></section>
<section><h2>Explore one family</h2><div class="atlas-tabs" role="group" aria-label="Choose a model family">{"".join(tabs)}</div>{"".join(panels)}</section>
<section><h2>Quiz: who am I?</h2><div class="quiz" data-module="atlas-quiz">{quiz}<p class="quiz-result" hidden aria-live="polite"></p><button class="btn quiet quiz-again" type="button">Try again</button></div>
<p class="prose">Then see the <a href="field-guide.html">field guide</a> for how these families stand in 2026.</p></section>
</main>
<script>window.MINDMAPS = window.MINDMAPS || {{}}; Object.assign(window.MINDMAPS, {json.dumps(maps, ensure_ascii=False)});
document.querySelectorAll(".atlas-tab").forEach((b) => b.addEventListener("click", () => {{ document.querySelectorAll(".atlas-tab").forEach((x) => x.setAttribute("aria-pressed", x === b)); document.querySelectorAll(".atlas-panel").forEach((p) => (p.hidden = p.dataset.k !== b.dataset.k)); }}));</script>
<script src="assets/js/mindmap.js?v={VER}"></script>
""" + foot(0)
    return page


def spiral_page(mods):
    titles = {m["id"]: m["title"] for m in mods}
    data = [dict(id=t["id"], name=t["name"], icon=t["icon"], sys=cm(t["sys"]), stops=[dict(m=a, slug=SLUGS.get(a, ""), title=titles.get(a, ""), what=b, q=c, a=d) for a, b, c, d in t["stops"]]) for t in THREADS]
    chips_ = "".join(f'<button class="narr-lang sp-chip" type="button" data-t="{t["id"]}" aria-pressed="false">{esc(t["name"])}</button>' for t in THREADS)
    page = head(f"Concept spiral · {SITE}", "Every core idea of the course met three times, one level deeper each time.", 0) + topbar(0, "spiral.html")
    page += f"""<main id="main" class="wrap">
<header class="gohead"><p class="eyebrow">Spiral curriculum</p><h1>Concept spiral</h1>
<p class="summary">The course is a spiral: each core idea appears in Go 1 as a picture, returns in Go 2 as a mechanism, and again in Go 3 as a research tool. Select a thread to follow it outward, then test yourself with questions from every level.</p></header>
<div class="spiral-wrap"><div><svg class="spiral-svg" viewBox="-430 -340 860 680" role="img" aria-label="Concept spiral"></svg>
<p class="small muted">Inner ring: Go 1 · middle: Go 2 · outer: Go 3. Each coloured line is one idea; select it or a dot.</p></div>
<div><div class="thread-list" role="group" aria-label="Threads">{chips_}</div><div class="sp-panel atlas-card"><h3 style="margin-top:0">Pick a thread</h3><p>Or press <b>Quiz me</b> for a random question from any go.</p></div>
<div class="btnrow"><button class="btn sp-quiz" type="button">Quiz me</button><button class="btn quiet sp-play" type="button">Animate all threads</button></div><div class="sp-q"></div></div></div>
</main>
<script>
(function(){{
const T = {json.dumps(data, ensure_ascii=False)}, NS = "http://www.w3.org/2000/svg", R = [95, 185, 275], svg = document.querySelector(".spiral-svg");
const css = (v) => getComputedStyle(document.documentElement).getPropertyValue(v).trim(), col = (s) => css("--" + (s === "neutral" ? "ink-soft" : s));
const el = (t, a, p) => {{ const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); p && p.append(e); return e; }};
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c]));
R.forEach((r, i) => {{ el("circle", {{ cx: 0, cy: 0, r, class: "ring" }}, svg); const t = el("text", {{ x: 0, y: -r + 16, "text-anchor": "middle", style: "font-size:12px;opacity:.6" }}, svg); t.textContent = "Go " + (i + 1); }});
const lines = {{}};
T.forEach((t, k) => {{
  const a0 = (2 * Math.PI * k) / T.length, pts = t.stops.map((s, i) => {{ const a = a0 + i * 0.32; return [R[i] * Math.cos(a), R[i] * Math.sin(a)]; }});
  const d = `M0,0 Q${{pts[0][0] * 0.5}},${{pts[0][1] * 0.5 - 10}} ${{pts[0][0]}},${{pts[0][1]}} ` + pts.slice(1).map((p, i) => `Q${{(pts[i][0] + p[0]) / 2 * 1.08}},${{(pts[i][1] + p[1]) / 2 * 1.08}} ${{p[0]}},${{p[1]}}`).join(" ");
  const pth = el("path", {{ d, class: "thr", stroke: col(t.sys) }}, svg); lines[t.id] = pth; pth.addEventListener("click", () => pick(t.id));
  pts.forEach((p, i) => {{ const g = el("g", {{ class: "stop", tabindex: 0 }}, svg); el("circle", {{ cx: p[0], cy: p[1], r: 9, fill: col(t.sys) }}, g); g.addEventListener("click", () => pick(t.id)); if (i === 2) {{ const tx = el("text", {{ x: p[0] * 1.1, y: p[1] * 1.1 + 4, "text-anchor": p[0] > 0 ? "start" : "end" }}, svg); tx.textContent = t.name; }} }});
}});
el("circle", {{ cx: 0, cy: 0, r: 26, fill: css("--ink") }}, svg); const c = el("text", {{ x: 0, y: 5, "text-anchor": "middle", style: `fill:${{css("--paper")}};font-weight:700` }}, svg); c.textContent = "QML";
const panel = document.querySelector(".sp-panel");
function pick(id) {{
  const t = T.find((x) => x.id === id);
  Object.entries(lines).forEach(([k, p]) => p.classList.toggle("on", k === id));
  document.querySelectorAll(".sp-chip").forEach((b) => b.setAttribute("aria-pressed", b.dataset.t === id));
  panel.innerHTML = `<h3 style="margin-top:0">${{esc(t.name)}}</h3>` + t.stops.map((s, i) => `<div class="thread-step g${{i + 1}}" style="margin-bottom:8px"><div class="tgo">Go ${{i + 1}} · <a href="modules/${{s.slug}}.html">${{s.m}} ${{esc(s.title)}}</a></div>${{esc(s.what)}}<div class="thread-recall"><b>Recall:</b> ${{esc(s.q)}} <button class="btn quiet" type="button">Show answer</button><div class="ans">${{esc(s.a)}}</div></div></div>`).join("");
  panel.querySelectorAll(".thread-recall button").forEach((b) => b.addEventListener("click", () => {{ const r = b.closest(".thread-recall"); r.classList.toggle("open"); b.textContent = r.classList.contains("open") ? "Hide" : "Show answer"; }}));
}}
document.querySelectorAll(".sp-chip").forEach((b) => b.addEventListener("click", () => pick(b.dataset.t)));
document.querySelector(".sp-play").addEventListener("click", () => {{ T.forEach((t, i) => setTimeout(() => pick(t.id), i * 900)); }});
document.querySelector(".sp-quiz").addEventListener("click", () => {{
  const t = T[Math.floor(Math.random() * T.length)], i = Math.floor(Math.random() * 3), s = t.stops[i], box = document.querySelector(".sp-q");
  box.innerHTML = `<div class="thread-recall" style="margin-top:12px"><b>Go ${{i + 1}} · ${{esc(t.name)}}:</b> ${{esc(s.q)}} <button class="btn quiet" type="button">Show answer</button><div class="ans">${{esc(s.a)}} <a href="modules/${{s.slug}}.html">Open module ${{s.m}}</a></div></div>`;
  box.querySelector("button").addEventListener("click", (e) => {{ const r = e.target.closest(".thread-recall"); r.classList.toggle("open"); e.target.textContent = r.classList.contains("open") ? "Hide" : "Show answer"; }});
  pick(t.id);
}});
}})();
</script>
""" + foot(0)
    return page


def _plain(t):
    t = re.sub(r"<sub>(.*?)</sub>", r"_\1", t); t = re.sub(r"<sup>(.*?)</sup>", r"^\1", t)
    t = re.sub(r"<br\s*/?>", " ", t); t = re.sub(r"<[^>]+>", "", t)
    return html.unescape(t).replace(" ", " ").strip()


def concepts_page():
    n = sum(len(g["items"]) for g in CGROUPS)
    chain = [("Go 1: foundations", ["state", "gates"]), ("Go 2: build", ["learn", "algos"]), ("Go 2 and Go 3: limits and evidence", ["limits", "eval"])]
    gname = {g["key"]: g for g in CGROUPS}
    chain_html = "".join(f'<div class="cx-stage"><p class="eyebrow">{esc(st)}</p><div class="cx-chips">' + "".join(
        f'<a class="cx-chip" href="#g-{k}"><i class="c-{gname[k]["sys"]}"></i>{esc(gname[k]["short"])} <span class="muted">{len(gname[k]["items"])}</span></a>' for k in ks) + "</div></div>" for st, ks in chain)
    filters = '<button class="narr-lang cx-f" type="button" data-g="all" aria-pressed="true">All</button>' + "".join(
        f'<button class="narr-lang cx-f" type="button" data-g="{g["key"]}" aria-pressed="false"><i class="c-{g["sys"]}"></i>{esc(g["short"])}</button>' for g in CGROUPS)
    secs = []
    for g in CGROUPS:
        cards = []
        for c in g["items"]:
            parts = [f'<p class="cx-plain">{c["plain"]}</p>']
            if c["eq"]: parts.append(c["eq"])
            if c["syms"]:
                parts.append('<table class="tbl cx-syms"><tbody>' + "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in c["syms"]) + "</tbody></table>")
            if c["ex"]: parts.append(f'<div class="callout try"><h4>Worked example</h4><p>{c["ex"]}</p></div>')
            if c["calc"]:
                ins = "".join(f'<label><span>{esc(lb)}</span><input type="number" data-v="{vid}" value="{dv}" step="{stp}"></label>' for vid, lb, dv, stp in c["calc"]["inputs"])
                outs = "".join(f'<div class="cx-out" data-js="{esc(js)}" data-d="{d}"><span>{esc(lb)}</span><b>…</b></div>' for lb, js, d in c["calc"]["outs"])
                parts.append(f'<div class="cx-calc" aria-live="polite"><p class="eyebrow">Try it · illustrative numbers</p><div class="cx-ins">{ins}</div><div class="cx-outs">{outs}</div></div>')
            if c["why"]: parts.append(f'<p class="cx-why"><b>Intuition.</b> {c["why"]}</p>')
            if c["gcam"]: parts.append(f'<div class="callout gcam"><h4>Where it appears in the course</h4><p>{c["gcam"]}</p></div>')
            if c["trap"]: parts.append(f'<div class="callout trap"><h4>Watch out</h4><p>{c["trap"]}</p></div>')
            if c["check"]:
                q, opts, a, why = c["check"]
                ob = "".join(f'<button class="opt" type="button">{o}</button>' for o in opts)
                parts.append(f'<div class="quiz" data-module="concept-{c["key"]}"><div class="q" data-answer="{a}"><p><b>Check yourself.</b> {q}</p><div class="opts">{ob}</div><p class="fb" hidden><b class="verdict"></b>{why}</p></div><p class="quiz-result" hidden aria-live="polite"></p></div>')
            if c["link"] and c["link"] in SLUGS.values():
                parts.append(f'<p class="small"><a href="modules/{c["link"]}.html">Course module that teaches this →</a></p>')
            words = esc(_plain(c["name"] + " " + c["plain"] + " " + c["gcam"]).lower())
            cards.append(f'<details class="cx-card" id="c-{c["key"]}" data-words="{words}"><summary><span class="cx-name">{c["name"]}</span><span class="cx-tags">{"<span class=cx-t>equation</span>" if c["eq"] else ""}{"<span class=cx-t>calculator</span>" if c["calc"] else ""}</span></summary><div class="cx-body">{"".join(parts)}</div></details>')
        secs.append(f'<section class="cx-group" id="g-{g["key"]}" data-g="{g["key"]}"><h2><span class="sys-chip"><i class="c-{g["sys"]}"></i>{esc(g["where"])}</span><br>{esc(g["name"])}</h2><p class="prose muted">{esc(g["intro"])}</p>{"".join(cards)}</section>')
    page = head(f"Concept atlas · {SITE}", f"Every basic idea in quantum computing and hybrid quantum machine learning: {n} concepts with plain explanations, equations, worked examples and calculators.", 0) + topbar(0, "concepts.html")
    page += f"""<main id="main" class="wrap">
<header class="gohead go2"><p class="eyebrow"><span class="golevel">Reference</span> Companion to all three goes</p><h1>Concept atlas</h1>
<p class="summary">{n} ideas that quantum computing and hybrid quantum machine learning are built from, from amplitudes and the Born rule to barren plateaus and classical surrogates. Each card gives the idea in plain words, the equation with every symbol explained, a worked example, where it appears in the course, and a common mistake. Many have a small calculator.</p>
<p class="small muted">Equations follow the sources at the bottom. Worked examples use the numbers of the course labs; rules of thumb are labelled as such.</p></header>
<section><h2>How the pieces fit</h2><div class="cx-chain">{chain_html}</div></section>
<section class="cx-tools"><label class="cx-search"><span>Search concepts</span><input type="search" id="cx-q" placeholder="for example: shots, kernel, plateau, QUBO"></label>
<div class="btnrow" role="group" aria-label="Filter by group">{filters}</div>
<div class="btnrow"><button class="btn quiet" type="button" id="cx-open">Open all cards</button><button class="btn quiet" type="button" id="cx-close">Close all cards</button><a class="btn quiet" href="study-guide/QML-Concept-Atlas.md">Download as Markdown</a></div>
<p class="small muted" id="cx-count" aria-live="polite"></p></section>
{"".join(secs)}
<section><h2>Sources</h2><ul class="reslist">
<li><a href="https://doi.org/10.1017/CBO9780511976667">Nielsen and Chuang, Quantum Computation and Quantum Information</a><span class="why">States, gates, measurement, entanglement and error correction.</span></li>
<li><a href="https://arxiv.org/abs/2012.09265">Cerezo et al. (2021), Variational quantum algorithms</a><span class="why">The hybrid loop, VQE, QAOA and trainability.</span></li>
<li><a href="https://arxiv.org/abs/2008.08605">Schuld, Sweke and Meyer (2021)</a><span class="why">Encodings and Fourier series.</span></li>
<li><a href="https://arxiv.org/abs/2405.00781">Larocca et al. (2025), Barren plateaus in variational quantum computing</a><span class="why">Trainability.</span></li>
<li><a href="https://arxiv.org/abs/2403.07059">Bowles, Ahmed and Schuld (2024)</a><span class="why">Benchmarking and evidence.</span></li></ul></section>
</main>
<script src="assets/js/concepts.js?v={VER}"></script>
""" + foot(0)
    return page


def concepts_markdown():
    n = sum(len(g["items"]) for g in CGROUPS)
    out = ["# Concept atlas: quantum computing and hybrid quantum machine learning", "",
           f"{n} basic ideas, rules and equations used in quantum computing and hybrid quantum machine learning.",
           "Generated from `content/concepts.py` by `build.py`; the interactive version with calculators is `concepts.html` on the course site.",
           "Equations follow the sources listed on the web page. Worked examples use the numbers of the course labs.", ""]
    out.append("## Contents"); out.append("")
    for g in CGROUPS:
        out.append(f"- **{g['name']}**: " + ", ".join(_plain(c["name"]) for c in g["items"]))
    out.append("")
    for g in CGROUPS:
        out += [f"## {g['name']}", "", f"*{g['where']}.* {g['intro']}", ""]
        for c in g["items"]:
            out += [f"### {_plain(c['name'])}", "", _plain(c["plain"]), ""]
            if c["eq"]:
                for line in re.findall(r"<div class='eq'>(.*?)</div>", c["eq"]): out.append(f"    {_plain(line)}")
                out.append("")
            if c["syms"]:
                out += ["| Symbol | Meaning |", "| --- | --- |"] + [f"| {_plain(a)} | {_plain(b)} |" for a, b in c["syms"]] + [""]
            for lab, k in (("Worked example", "ex"), ("Intuition", "why"), ("Where it appears in the course", "gcam"), ("Watch out", "trap")):
                if c[k]: out += [f"**{lab}.** {_plain(c[k])}", ""]
            if c["check"]:
                q, opts, a, why = c["check"]
                out += [f"**Check yourself.** {_plain(q)}", ""] + [f"{'abcd'[i]}) {_plain(o)}" for i, o in enumerate(opts)] + ["", f"*Answer: {'abcd'[a]}. {_plain(why)}*", ""]
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------ causal loop atlas (Dec 2026)


def loops_page():
    nloops = sum(len(m["loops"]) for m in CLOOPS)
    nR = sum(1 for m in CLOOPS for l in m["loops"] if l[0].startswith("R"))
    jump = "".join(f'<a href="#cl-{m["key"]}"><i class="c-{m["sys"]}"></i>{esc(m["name"])}</a>' for m in CLOOPS)
    secs = []
    for m in CLOOPS:
        parts = [f'<p class="prose">{m["intro"]}</p>',
                 f'<p class="cl-present"><a class="btn quiet" href="decks/loops-{m["key"]}.html">Present {esc(m["name"])} as slides</a><span class="small muted">{deck_len(m)} slides, one loop or stage at a time</span></p>',
                 f'<figure class="cl-card"><div class="cl-fig" data-cl="{esc(json.dumps(m["dia"], ensure_ascii=False))}"><p class="muted">The diagram needs JavaScript. The loops are listed below.</p></div><figcaption>{esc(m["cap"])}</figcaption></figure>']
        if m["loops"]:
            parts.append('<ul class="cl-loops">' + "".join(
                f'<li><span class="cl-sw {t[0]}">{t}</span><span><b>{ti}.</b> {tx}<span class="cl-ring">{esc(ring)}</span></span></li>' for t, ti, tx, ring in m["loops"]) + "</ul>")
        if m["note"]: parts.append(f'<div class="callout"><p>{m["note"]}</p></div>')
        if m["check"]:
            q, opts, a, why = m["check"]
            ob = "".join(f'<button class="opt" type="button">{o}</button>' for o in opts)
            parts.append(f'<div class="quiz" data-module="loops-{m["key"]}"><div class="q" data-answer="{a}"><p><b>Check yourself.</b> {q}</p><div class="opts">{ob}</div><p class="fb" hidden><b class="verdict"></b>{why}</p></div><p class="quiz-result" hidden aria-live="polite"></p></div>')
        if m["concepts"]: parts.append(f'<p class="small"><a href="concepts.html#{m["concepts"]}">The rules behind these arrows, in the concept atlas →</a></p>')
        secs.append(f'<section class="cl-model" id="cl-{m["key"]}"><h2><span class="sys-chip"><i class="c-{m["sys"]}"></i>{esc(m["where"])}</span><br>{esc(m["name"])}</h2>{"".join(parts)}</section>')
    page = head(f"Causal loop atlas · {SITE}", f"Causal loop diagrams for hybrid quantum machine learning: {nloops} feedback loops in training, trainability, noise, error correction and the research field, each explained in plain words.", 0) + topbar(0, "causal-loops.html")
    page += f"""<main id="main" class="wrap">
<header class="gohead go2"><p class="eyebrow"><span class="golevel">Reference</span> Companion to the concept atlas</p><h1>Causal loop atlas</h1>
<p class="summary">Hybrid quantum machine learning is full of feedback: training, the pull between trainability and simulability, noise against depth, error correction, and the research field itself. Each picture shows what pushes on what, and where a loop corrects itself or feeds itself: {nloops} loops in all, {nR} of them reinforcing.</p>
<p class="small muted">The diagrams show structure, not numbers. Every arrow restates a rule from the <a href="concepts.html">concept atlas</a>, which follows the sources cited there. <a href="study-guide/QML-Causal-Loops.md">Download the loops as Markdown</a>. Every diagram also has a slide presentation that lights up one loop at a time: use the Present button in its section.</p>
<nav class="cl-jump" aria-label="Diagrams on this page">{jump}</nav></header>
<section><h2>How to read these diagrams</h2>
<p class="prose">Follow an arrow from cause to effect. Then go round a closed ring of arrows and count the minus signs: an even count (or none) means the ring feeds itself, an odd count means it corrects itself.</p>
<ul class="cl-key">
<li><span class="cl-sw pos">+</span><span><b>Same direction.</b> When the cause goes up, the effect goes up. When it goes down, the effect goes down.</span></li>
<li><span class="cl-sw neg">−</span><span><b>Opposite direction.</b> When the cause goes up, the effect goes down.</span></li>
<li><span class="cl-sw R">R</span><span><b>Reinforcing loop.</b> A change comes back round as more of the same. Growth or collapse.</span></li>
<li><span class="cl-sw">B</span><span><b>Balancing loop.</b> A change comes back round as a push the other way. Settles toward a level.</span></li>
<li><span class="cl-sw box"></span><span><b>Dashed box.</b> An input set from outside, or an outcome handed on.</span></li>
<li><span class="cl-sw dash"></span><span><b>Dashed arrow.</b> A link that acts only in some settings.</span></li>
</ul></section>
{"".join(secs)}
</main>
<script src="assets/js/loops.js?v={VER}"></script>
""" + foot(0)
    return page


def loops_markdown():
    out = ["# Causal loops in hybrid quantum machine learning", "",
           "The feedback loops in training, trainability, noise, error correction and the research field, one section per diagram.",
           "Generated from `content/loops.py` by `build.py`; the diagrams are in `causal-loops.html` on the course site.",
           "Notation: `A → B (+)` means B moves the same way as A; `(−)` means the opposite way. B = balancing loop, R = reinforcing loop.", ""]
    for m in CLOOPS:
        out += [f"## {m['name']}", "", f"*{m['where']}.* {_plain(m['intro'])}", ""]
        for t, ti, tx, ring in m["loops"]:
            out += [f"- **{t} {_plain(ti)}.** {_plain(tx)}", f"  `{ring}`"]
        if m["loops"]: out.append("")
        if m["note"]: out += [_plain(m["note"]), ""]
        d = m["dia"]; lab = {k: v[2].replace("\n", " ") for k, v in d["n"].items()}
        out.append("Links in the diagram:"); out.append("")
        for e in d["e"]:
            o = e[4] if len(e) > 4 else {}
            sign = {"+": " (+)", "-": " (−)"}.get(e[2], "")
            extra = (f" [{o['l']}]" if o.get("l") else "") + (" (dashed)" if o.get("d") else "")
            out.append(f"- {lab[e[0]]} → {lab[e[1]]}{sign}{extra}")
        out += ["", f"{m['cap']}", ""]
    return "\n".join(out) + "\n"


def deck_len(m):
    return 2 + len(m["steps"]) + 2


def loop_deck_page(m):
    """One presentation: title, the whole diagram, one slide per loop or stage (lit up on the diagram), a question, takeaways."""
    lp = {t: (ti, tx, ring) for t, ti, tx, ring in m["loops"]}
    sl = [f'<section class="ld-slide ld-title" data-kind="text" data-title="{esc(m["name"])}"><p class="eyebrow"><span class="sys-chip"><i class="c-{m["sys"]}"></i>{esc(m["where"])}</span></p><h1>{esc(m["name"])}</h1><p class="summary">{m["intro"]}</p><p class="small muted">Press → or Next to step through. F opens full screen.</p></section>',
          f'<section class="ld-slide" data-kind="dia" data-hl="" data-title="The whole picture"><div class="ld-cap"><span class="cl-sw box"></span><div><h2>The whole picture</h2><p>{esc(m["cap"])}</p></div></div></section>']
    for title, text, edges in m["steps"]:
        if title.startswith("@"):
            t = title[1:]; ti, tx, ring = lp[t]
            kind = "Reinforcing loop" if t.startswith("R") else "Balancing loop"
            sl.append(f'<section class="ld-slide" data-kind="dia" data-hl="{edges}" data-lp="{t}" data-title="{esc(_plain(ti))}"><div class="ld-cap"><span class="cl-sw {t[0]}">{t}</span><div><h2>{ti} <span class="small muted">· {kind}</span></h2><p>{tx}</p><span class="cl-ring">{esc(ring)}</span></div></div></section>')
        else:
            sl.append(f'<section class="ld-slide" data-kind="dia" data-hl="{edges}" data-title="{esc(title)}"><div class="ld-cap"><span class="cl-sw dash"></span><div><h2>{esc(title)}</h2><p>{text}</p></div></div></section>')
    q, opts, a, why = m["check"]
    ob = "".join(f'<button class="opt" type="button">{o}</button>' for o in opts)
    sl.append(f'<section class="ld-slide" data-kind="text" data-title="Check yourself"><div class="quiz" data-module="loopdeck-{m["key"]}"><div class="q" data-answer="{a}"><h2>Check yourself</h2><p>{q}</p><div class="opts">{ob}</div><p class="fb" hidden><b class="verdict"></b>{why}</p></div><p class="quiz-result" hidden aria-live="polite"></p></div></section>')
    extra = (" " + m["note"]) if m["note"] else ""
    sl.append(f'<section class="ld-slide" data-kind="text" data-title="Takeaways"><h2>Three things to remember</h2><ol class="ld-take">{"".join(f"<li>{t}</li>" for t in m["take"])}</ol><p class="small">{extra} <a href="../causal-loops.html#cl-{m["key"]}">Back to the atlas</a> · <a href="../concepts.html#{m["concepts"]}">The rules behind these arrows</a></p></section>')
    others = "".join(f'<li><a href="loops-{o["key"]}.html"{" aria-current=page" if o["key"] == m["key"] else ""}><b>{esc(o["name"])}</b><span>{esc(o["where"])} · {deck_len(o)} slides</span></a></li>' for o in CLOOPS)
    page = head(f"{m['name']} causal loops, presentation · {SITE}", f"Slide presentation of the causal loops: {m['name']}. {_plain(m['intro'])}", 1) + topbar(1, "causal-loops.html")
    page += f"""<main id="main" class="wrap">
<p class="small" style="margin-top:16px"><a href="../causal-loops.html#cl-{m["key"]}">← Causal loop atlas</a></p>
<div class="ld" aria-roledescription="slide deck" aria-label="{esc(m["name"])} causal loops">
<div class="ld-top"><b class="ld-name">{esc(m["name"])}</b><span class="small muted">Causal loops</span><span class="ld-count" aria-live="polite"></span></div>
<div class="ld-stage"><div class="cl-fig" data-cl="{esc(json.dumps(m["dia"], ensure_ascii=False))}"><p class="muted">The diagram needs JavaScript.</p></div></div>
{"".join(sl)}
<div class="ld-bar"><button class="btn quiet ld-prev" type="button">← Back</button><button class="btn ld-next" type="button">Next →</button><div class="ld-dots"></div><button class="btn quiet ld-full" type="button">Full screen</button></div>
</div>
<p class="small muted">The diagram shows structure only: which variable pushes on which, and in which direction. It carries no numbers.</p>
<section><h2>All presentations</h2><ul class="ld-list">{others}</ul></section>
</main>
<script src="../assets/js/loops.js?v={VER}"></script><script src="../assets/js/loopdeck.js?v={VER}"></script>
""" + foot(1)
    return page



def papers_page():
    tags = sorted({p[3] for p in PAPERS})
    flt = '<button class="narr-lang cx-f" type="button" data-g="all" aria-pressed="true">All</button>' + "".join(f'<button class="narr-lang cx-f" type="button" data-g="{esc(t)}" aria-pressed="false">{esc(t)}</button>' for t in tags)
    cards = ""
    for cite, title, url, tag, mid, q, did, found, note in PAPERS:
        words = esc((cite + " " + title + " " + q + " " + found).lower())
        cards += (f'<section class="cx-group" data-g="{esc(tag)}"><details class="cx-card" data-words="{words}"><summary><span class="cx-name">{esc(title)}</span><span class="cx-tags"><span class="cx-t">{esc(cite)}</span><span class="cx-t">{esc(tag)}</span></span></summary>'
                  f'<div class="cx-body"><p class="cx-plain"><b>The question.</b> {esc(q)}</p><p><b>What they did.</b> {esc(did)}</p><div class="callout try"><h4>What they found</h4><p>{esc(found)}</p></div>'
                  f'<p class="cx-why"><b>Why it matters, and the caveat.</b> {esc(note)}</p><p class="small"><a href="{esc(url)}" target="_blank" rel="noopener">Read the paper</a> · <a href="modules/{slug_of(mid)}.html">Course module {mid} that uses it →</a></p></div></details></section>')
    page = head(f"Paper studies · {SITE}", f"{len(PAPERS)} landmark papers in quantum machine learning, each in four plain sentences: the question, what was done, the finding and the caveat.", 0) + topbar(0, "papers.html")
    page += f"""<main id="main" class="wrap">
<header class="gohead go3"><p class="eyebrow"><span class="golevel">Go 3 · Research Frontier</span> Reading list with summaries</p><h1>Paper studies</h1>
<p class="summary">{len(PAPERS)} papers that shaped hybrid quantum machine learning, from the naming of the NISQ era to generative quantum advantage. Each card gives the question, what was done, the finding, and why it matters with its caveat, and links to the module that builds on it.</p>
<p class="small muted">Summaries are in the course's own words, written from the abstracts and main results. Read the original before citing any number.</p></header>
<section class="cx-tools"><label class="cx-search"><span>Search papers</span><input type="search" id="cx-q" placeholder="for example: kernel, plateau, benchmark"></label>
<div class="btnrow" role="group" aria-label="Filter by theme">{flt}</div>
<div class="btnrow"><button class="btn quiet" type="button" id="cx-open">Open all</button><button class="btn quiet" type="button" id="cx-close">Close all</button></div><p class="small muted" id="cx-count" aria-live="polite"></p></section>
{cards}
<section><h2>How to study a paper</h2><ol class="prose"><li>Write the question in one sentence before reading the results.</li><li>Note the size: qubits, depth, shots, hardware or simulator.</li><li>Find the classical comparison and how it was tuned.</li><li>State what the paper does <i>not</i> show.</li><li>Reproduce one number with the course simulator if you can.</li></ol></section>
</main>
<script src="assets/js/concepts.js?v={VER}"></script>
""" + foot(0)
    return page


FIELD_SCALE = [
    ("Exact simulation on a laptop", "about 30 qubits", "16 GiB of memory for the statevector; where most published hybrid QML is developed."),
    ("Exact simulation on supercomputers", "about 45–50 qubits", "Memory doubles per qubit. Structured, shallow or noisy circuits can be simulated far beyond this with tensor networks and related methods."),
    ("Typical published hybrid QML study", "4–20 qubits, simulated", "After classical feature reduction to a handful of angles. Datasets of hundreds to a few thousand samples."),
    ("Largest QML runs on hardware", "about 100–156 qubits", "Problem-tailored quantum kernels with error mitigation on superconducting processors; classification of specially structured data."),
    ("'Utility-scale' physics circuits", "about 100–130 qubits, a few thousand two-qubit gates", "Mitigated expectation values beyond brute-force simulation; classical methods have often caught up afterwards."),
    ("Generative models trained classically", "up to about 1,000 qubits", "Training on classical computers for circuit families with classically computable losses; quantum hardware needed only to sample."),
    ("Optimisation", "thousands of variables on annealers; about 100 qubits with QAOA", "No demonstrated advantage over classical solvers, which handle millions of variables."),
    ("Chemistry with VQE", "up to about 20–30 qubits with useful accuracy", "Small molecules. Industrial targets need about 100–300 logical qubits and error correction."),
    ("Error-corrected logical qubits", "tens demonstrated", "Below-threshold operation since 2024; roadmaps aim at hundreds of logical qubits around the end of the decade."),
]
FIELD_TRENDS = [
    ("From 'does it work?' to 'is it better than classical?'", "Large controlled benchmarks found tuned classical models generally ahead of popular quantum models on ordinary data. Fair baselines, ablations and open code are now expected.", "3.2"),
    ("The trainability–simulability tension", "Circuits proven free of barren plateaus are often classically simulable. New proposals must argue both trainability and classical hardness.", "2.8"),
    ("Dequantization and classical surrogates", "Trained variational models can frequently be replaced by classical Fourier or kernel models; several linear-algebra speed-ups were matched classically.", "3.2"),
    ("Train classically, deploy quantumly", "Generative models whose training loss is classically computable are trained at hundreds to a thousand qubits, leaving only sampling to the quantum device.", "3.6"),
    ("Generative and sampling-based advantage", "The best-founded advantage results in learning now concern sampling and generative modelling rather than classification.", "3.6"),
    ("Quantum data and learning from experiments", "Provable and demonstrated advantages when the data are quantum states from sensors or simulators, processed with quantum memory.", "3.1"),
    ("Kernels with structure", "Covariant and bandwidth-tuned kernels fight exponential concentration; the largest hardware QML demonstrations use them.", "2.5"),
    ("Reservoirs and analogue hardware", "Fixed quantum dynamics with a trained linear readout avoid quantum gradients and suit neutral-atom and photonic machines.", "3.4"),
    ("Geometric (symmetry-aware) models", "Building data symmetries into circuits improves trainability and generalisation, mainly for quantum data.", "2.8"),
    ("Early fault tolerance", "Error correction below threshold and tens of logical qubits shift attention to algorithms for a few hundred logical qubits, with full resource accounting.", "3.7"),
    ("Hybrid quantum–HPC workflows and AI for quantum", "Quantum processors as accelerators inside supercomputing workflows; machine learning used for decoding, calibration and circuit design.", "3.8"),
    ("Applications: chemistry first", "Materials and chemistry keep the firmest case; optimisation and finance claims face stronger classical baselines.", "3.5"),
]


def field_page():
    sc = "".join(f"<tr><td><b>{esc(a)}</b></td><td>{esc(b)}</td><td>{esc(c)}</td></tr>" for a, b, c in FIELD_SCALE)
    tr = "".join(f'<li><b>{esc(a)}.</b> {esc(b)} <a class="small" href="modules/{slug_of(m)}.html">Module {m}</a></li>' for a, b, m in FIELD_TRENDS)
    mo = "".join(f'<tr><td><b>{esc(M["name"])}</b></td><td>{esc(dict(M["facts"])["Trains"])}</td><td>{esc(dict(M["facts"])["Strength"])}</td><td>{esc(dict(M["facts"])["Main limit"])}</td></tr>' for M in MODELS)
    page = head(f"Field guide 2026 · {SITE}", "How big a problem hybrid quantum machine learning can handle, the current trends and the model families, as of December 2026.", 0) + topbar(0, "field-guide.html")
    page += f"""<main id="main" class="wrap">
<header class="gohead go3"><p class="eyebrow"><span class="golevel">Go 3 · Research Frontier</span> Status as of December 2026</p><h1>Field guide: how big, which trends, which models</h1>
<p class="summary">Three questions every newcomer asks about hybrid quantum machine learning, answered briefly with pointers into the course. This page dates quickly: check the sources at the bottom for anything you plan to cite.</p></header>
<section><h2>1. How big a problem can hybrid QML handle?</h2>
<p class="prose">Two different sizes matter: how big a <b>circuit</b> can run, and how big a <b>dataset or decision problem</b> fits into it. Circuits of 100 or more qubits now run, but only a few thousand two-qubit gates deep before noise wins. Data are the tighter limit: with angle encoding you get roughly one feature per qubit, kernels need a number of circuits that grows with the square of the dataset, and every training step costs two circuits per parameter. So practical hybrid QML today works on <b>tens of features after classical compression, hundreds to a few thousand samples, and tens to about a hundred parameters</b>. On problems of that size, good classical methods are fast and accurate, which is why no practical advantage has been shown on ordinary data.</p>
<div class="tscroll"><table class="tbl"><thead><tr><th>Setting</th><th>Scale reached</th><th>What that means</th></tr></thead><tbody>{sc}</tbody></table></div>
<p class="small muted">Orders of magnitude from the sources below and the modules of Go 3. Use the <a href="modules/{slug_of("3.1")}.html#explore">frontier explorer</a> and the <a href="modules/{slug_of("3.8")}.html#explore">shot-budget explorer</a> to test a specific plan.</p>
<div class="callout research"><h4>Where larger problems are expected first</h4><p>Simulating molecules and materials (battery cathodes, catalysts, carbon capture) on error-corrected machines with a few hundred to a few thousand logical qubits; sampling and generative tasks; and learning from quantum data. For routing, scheduling and forecasting, treat quantum methods as research, with a classical solver as the baseline.</p></div></section>
<section><h2>2. What are the recent trends?</h2><ol class="prose">{tr}</ol></section>
<section><h2>3. What are the models?</h2><p class="prose">Ten families cover nearly all current work. Each has a card with an animation, a simulator and a mind map in the <a href="models.html">model atlas</a>.</p>
<div class="tscroll"><table class="tbl"><thead><tr><th>Model family</th><th>What is trained</th><th>Strength</th><th>Main limit</th></tr></thead><tbody>{mo}</tbody></table></div></section>
<section><h2>4. If you work on transport, energy or sustainability</h2><ul class="prose">
<li><b>Most credible long-term link:</b> quantum simulation of energy materials, feeding classical machine-learned models (<a href="modules/{slug_of("3.5")}.html">module 3.5</a>).</li>
<li><b>Good research topics now:</b> QUBO formulations and hybrid decomposition for charging, routing and signal timing with honest classical baselines (<a href="modules/{slug_of("3.3")}.html">3.3</a>); reservoir and generative models for mobility data (<a href="modules/{slug_of("3.4")}.html">3.4</a>, <a href="modules/{slug_of("3.6")}.html">3.6</a>); benchmarking studies (<a href="modules/{slug_of("3.2")}.html">3.2</a>).</li>
<li><b>What to avoid:</b> small simulated classifiers presented as quantum advantage.</li></ul></section>
<section><h2>Sources</h2><ul class="reslist">
<li><a href="https://arxiv.org/abs/2403.07059">Bowles, Ahmed and Schuld (2024), Better than classical?</a><span class="why">Controlled benchmark of 12 QML models on 160 datasets.</span></li>
<li><a href="https://arxiv.org/abs/2312.09121">Cerezo et al. (2023), Does provable absence of barren plateaus imply classical simulability?</a><span class="why">The trainability–simulability argument.</span></li>
<li><a href="https://www.nature.com/articles/s41534-025-01154-2">Agliardi et al. (2025), Mitigating exponential concentration in covariant quantum kernels, npj Quantum Information</a><span class="why">A 156-qubit kernel experiment, described by its authors as the largest QML demonstration on IBM hardware at the time.</span></li>
<li><a href="https://arxiv.org/abs/2503.02934">Recio-Armengol, Ahmed and Bowles (2025), Train on classical, deploy on quantum</a><span class="why">Generative models trained classically at up to a thousand qubits.</span></li>
<li><a href="https://arxiv.org/abs/2509.09033">Huang et al. (2025), Generative quantum advantage for classical and quantum problems</a><span class="why">Sampling-based learning advantage.</span></li>
<li><a href="https://arxiv.org/abs/2408.13687">Google Quantum AI (2024), Quantum error correction below the surface code threshold</a><span class="why">Exponential suppression of logical errors.</span></li>
<li><a href="https://quantumfrontiers.com/2026/04/09/unleashing-the-advantage-of-quantum-ai/">Quantum Frontiers (April 2026), Unleashing the advantage of quantum AI</a><span class="why">Theory of memory advantages for classical data with fewer than 100 logical qubits.</span></li>
<li><a href="https://link.springer.com/article/10.1007/s10462-026-11744-x">A systematic review of quantum machine learning (Artificial Intelligence Review, 2026)</a><span class="why">Recent survey: hybrid models match or marginally exceed baselines in reported studies; no reproducible advantage.</span></li>
<li><a href="https://arxiv.org/abs/2312.02279">Abbas et al. (2024), Challenges and opportunities in quantum optimization</a><span class="why">State of evidence in optimisation.</span></li></ul></section>
</main>
""" + foot(0)
    return page


def study_guide():
    """One beginner study guide (Markdown and web page) assembled from every module."""
    mods = load(); out = ["# Quantum computing and hybrid quantum machine learning from zero", "", "A beginner study guide built from the three goes of the course. Read a module's summary, do its worked numbers, then test yourself with the questions.", ""]
    for g in (1, 2, 3):
        out += [f"## Go {g}: {GO[g]['name']}", "", GO[g]["promise"], ""]
        for m in [x for x in mods if x["go"] == g]:
            out += [f"### {m['id']} {m['title']}", "", m["summary"], "", "**You can:** " + "; ".join(m["outcomes"]) + ".", "", "**Remember**", ""] + [f"- {t}" for t in m["takeaways"]] + ["", "**Words**", ""] + [f"- **{x['term']}**: {x['def']}" for x in m["glossary"]]
            qs = [q for q in QB if q[0] == m["id"]]
            out += ["", "**Test yourself**", ""] + [f"{i + 1}. {q[2]}\n   - *Answer:* {q[3]}" for i, q in enumerate(qs)] + [""]
    md = "\n".join(out) + "\n"
    os.makedirs(os.path.join(ROOT, "study-guide"), exist_ok=True)
    open(os.path.join(ROOT, "study-guide", "QML-Beginner-Study-Guide.md"), "w").write(md)
    body = []; inlist = False
    for line in md.splitlines():
        t = esc(line); t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t); t = re.sub(r"(?<!\*)\*(?!\*)(.+?)\*", r"<i>\1</i>", t)
        li = re.match(r"^(\s*)(?:- |\d+\. )(.*)$", t)
        if li and not line.startswith("#"):
            if not inlist: body.append("<ul>"); inlist = True
            body.append(f"<li>{li.group(2)}</li>"); continue
        if inlist: body.append("</ul>"); inlist = False
        if line.startswith("### "): body.append(f"<h3>{t[4:]}</h3>")
        elif line.startswith("## "): body.append(f"<h2>{t[3:]}</h2>")
        elif line.startswith("# "): continue
        elif line.strip(): body.append(f"<p>{t}</p>")
    if inlist: body.append("</ul>")
    page = head(f"Study guide · {SITE}", "Quantum computing and hybrid quantum machine learning from zero: one beginner study guide built from all course modules.", 1) + topbar(1, "toolkit.html")
    page += f"""<main id="main" class="wrap"><header class="page-head"><h1>Quantum computing and hybrid QML from zero</h1><p>One study guide built from every module: summaries, what to remember, the words, and questions with answers.</p>
<div class="cta"><a class="btn quiet" href="QML-Beginner-Study-Guide.md">Markdown</a><a class="btn quiet" href="QML-Concept-Atlas.md">Concept atlas (Markdown)</a><a class="btn quiet" href="QML-Causal-Loops.md">Causal loops (Markdown)</a></div></header>
<div class="prose">{"".join(body)}</div></main>""" + foot(1)
    open(os.path.join(ROOT, "study-guide", "index.html"), "w").write(page)


if __name__ == "__main__":
    build()
