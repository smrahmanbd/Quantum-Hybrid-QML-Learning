/* Concept atlas: search, filter, open/close and the small calculators. Numbers are illustrative. */
(function () {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const cards = $$(".cx-card"), groups = $$(".cx-group"), q = $("#cx-q"), count = $("#cx-count");
  let g = "all";

  function apply() {
    const term = (q && q.value || "").trim().toLowerCase();
    let shown = 0;
    groups.forEach((sec) => {
      const inGroup = g === "all" || sec.dataset.g === g;
      let any = 0;
      $$(".cx-card", sec).forEach((c) => {
        const ok = inGroup && (!term || c.dataset.words.includes(term));
        c.hidden = !ok; if (ok) { any++; shown++; if (term) c.open = true; }
      });
      sec.hidden = !any;
    });
    if (count) count.textContent = `Showing ${shown} of ${cards.length} concepts.`;
  }
  $$(".cx-f").forEach((b) => b.addEventListener("click", () => {
    g = b.dataset.g; $$(".cx-f").forEach((x) => x.setAttribute("aria-pressed", x === b ? "true" : "false")); apply();
  }));
  q && q.addEventListener("input", apply);
  const op = $("#cx-open"), cl = $("#cx-close");
  op && op.addEventListener("click", () => cards.forEach((c) => { if (!c.hidden) c.open = true; }));
  cl && cl.addEventListener("click", () => cards.forEach((c) => (c.open = false)));

  // open a card linked by #c-key
  function openHash() { const id = location.hash.slice(1); if (!id) return; const el = document.getElementById(id); if (el && el.tagName === "DETAILS") { el.open = true; el.scrollIntoView({ block: "start" }); } }
  window.addEventListener("hashchange", openHash);

  // calculators: each output holds a JS expression in the card's input names (content written by the course, not users)
  $$(".cx-calc").forEach((box) => {
    const ins = $$("input[data-v]", box), outs = $$(".cx-out", box);
    const names = ins.map((i) => i.dataset.v);
    const fns = outs.map((o) => { try { return new Function(...names, "return (" + o.dataset.js + ");"); } catch (e) { return null; } });
    function run() {
      const vals = ins.map((i) => parseFloat(i.value));
      outs.forEach((o, k) => {
        let v = NaN; try { v = fns[k] ? fns[k](...vals) : NaN; } catch (e) { v = NaN; }
        $("b", o).textContent = Number.isFinite(v) ? v.toLocaleString(undefined, { minimumFractionDigits: +o.dataset.d, maximumFractionDigits: +o.dataset.d }) : "–";
      });
    }
    ins.forEach((i) => i.addEventListener("input", run)); run();
  });
  apply(); openHash();
})();
