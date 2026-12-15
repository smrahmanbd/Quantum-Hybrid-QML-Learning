// Verify that every challenge's stated solution meets its goal, using the same cores as the site.
const fs = require("fs"), path = require("path");
globalThis.window = globalThis; window.QML = require(path.join(__dirname, "../assets/js/core.js"));
const src = fs.readFileSync(path.join(__dirname, "../assets/js/challenges.js"), "utf8");
const i = src.indexOf("  const SC = () => window.QML;"), j = src.indexOf("  window.IAMToyModels = M;");
const M = new Function(src.slice(i, j) + "; return M;")();
const CH = JSON.parse(fs.readFileSync(process.argv[2], "utf8")); let bad = 0;
for (const [mid, list] of Object.entries(CH)) for (const c of list) {
  const run = (p) => M[c.model](Object.assign({}, c.fixed, p)).value[c.metric];
  const hit = (v) => (c.op === "<=" ? v <= c.target + 1e-9 : c.op === ">=" ? v >= c.target - 1e-9 : Math.abs(v - c.target) <= c.tol);
  const start = Object.fromEntries(c.controls.map((k) => [k.id, k.value])), v0 = run(start), v1 = run(Object.assign({}, start, c.solution));
  const ok = hit(v1) && !hit(v0); if (!ok) bad++;
  console.log(mid, ok ? "ok " : "BAD", c.title, "| start", +v0.toPrecision(4), "| solution", +v1.toPrecision(4), c.op, c.target);
}
process.exit(bad ? 1 : 0);
