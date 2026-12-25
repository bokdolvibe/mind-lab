#!/usr/bin/env python3
"""Verify burnout-test scoring: JS syntax, data integrity, exhaustive reachability."""
import re, json, sys
from pathlib import Path
import quickjs

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "burnout-test" / "index.html"
src = HTML.read_text(encoding="utf-8")

# --- 1. extract main script and syntax-compile it in quickjs (no DOM execution) ---
scripts = [s for s in re.findall(r"<script>(.*?)</script>", src, flags=re.S) if 'SCORING START' in s]
assert len(scripts) == 1, f"expected 1 app script, found {len(scripts)}"
main_script = scripts[0]

ctx = quickjs.Context()
try:
    ctx.eval("new Function(" + json.dumps(main_script) + ");")
    print("[OK] inline <script> compiles without syntax errors")
except Exception as e:
    print("[FAIL] JS syntax error:", e)
    sys.exit(1)

# --- 2. extract SCORING block and run exhaustive verification ---
m = re.search(r"\[SCORING START\](.*?)\[SCORING END\]", main_script, flags=re.S)
assert m, "SCORING block not found"
scoring = m.group(1)
# the marker lives inside a block comment: drop the comment tail up to its close
if '*/' in scoring:
    scoring = scoring.split('*/', 1)[1]
# drop trailing comment opener of the [SCORING END] marker
scoring = re.sub(r"/\*\s*$", "", scoring)

JS_CHECK = """
(function(){
  var out = {errors: [], counts: {}, examples: {}, total: 0, archCounts: {}};
  var archKeys = Object.keys(ARCH);
  var qCount = QUESTIONS.length;
  if (qCount !== 10) out.errors.push('questions != 10: ' + qCount);
  QUESTIONS.forEach(function(q, qi){
    if (!q.chip || !q.q) out.errors.push('missing chip/q at ' + qi);
    if (q.options.length !== 4) out.errors.push('q' + qi + ' has ' + q.options.length + ' options');
    q.options.forEach(function(o, oi){
      if (archKeys.indexOf(o.arch) === -1) out.errors.push('unknown arch ' + o.arch + ' at q' + qi + ' o' + oi);
      if (!o.text || !o.emoji) out.errors.push('missing text/emoji at q' + qi + ' o' + oi);
      out.archCounts[o.arch] = (out.archCounts[o.arch]||0) + 1;
    });
  });
  // exhaustive over 4^10
  var total = Math.pow(4, qCount);
  var types = ['steady','caffeine','perfection','radar','autopilot','reboot'];
  types.forEach(function(t){ out.counts[t] = 0; });
  for (var i = 0; i < total; i++) {
    var x = i, ans = [];
    for (var q = 0; q < qCount; q++) { ans.push(x % 4); x = Math.floor(x / 4); }
    var r = scoreAnswers(ans);
    if (!out.counts.hasOwnProperty(r)) { out.errors.push('unknown result ' + r); break; }
    out.counts[r]++;
    if (!out.examples[r]) out.examples[r] = ans.slice();
  }
  out.total = total;
  // every type reachable?
  out.unreachable = types.filter(function(t){ return !out.counts[t]; });
  // sanity: verify each example re-scores the same and produce dims
  out.exampleDetail = {};
  Object.keys(out.examples).forEach(function(t){
    var ans = out.examples[t];
    var e=0,p=0,s=0,d=0,reb=0,st=0;
    ans.forEach(function(a, qi){
      var arch = QUESTIONS[qi].options[a].arch;
      var v = ARCH[arch];
      e+=v[0]; p+=v[1]; s+=v[2]; d+=v[3];
      if (arch==='reboot') reb++;
      if (arch==='steady') st++;
    });
    out.exampleDetail[t] = {answers: ans, e:e,p:p,s:s,d:d,reboot:reb,steady:st};
  });
  // TYPES integrity is checked separately via regex-free extraction below
  return JSON.stringify(out);
})();
"""

res = ctx.eval(scoring + "\n" + JS_CHECK)
data = json.loads(res)

print("[..] arch answer counts:", data["archCounts"])
print("[..] total combinations:", f"{data['total']:,}")
if data["errors"]:
    print("[FAIL] errors:", data["errors"])
    sys.exit(1)
for t, c in data["counts"].items():
    pct = c / data["total"] * 100
    print(f"  {t:11s} {c:>9,} combos  ({pct:5.1f}%)  example={data['exampleDetail'][t]['answers']}")
if data["unreachable"]:
    print("[FAIL] unreachable types:", data["unreachable"])
    sys.exit(1)
print("[OK] all 6 result types reachable")

# --- 3. static checks on TYPES & HTML structure ---
for tid in ["steady","caffeine","perfection","radar","autopilot","reboot"]:
    assert f"{tid}:" in src, f"TYPES missing {tid}"

batteries = {"steady":85,"caffeine":58,"perfection":42,"radar":35,"autopilot":22,"reboot":9}
# parse TYPES block via quickjs (it's plain object literal inside main script)
tm = re.search(r"var TYPES = (\{.*?\n    \});", main_script, flags=re.S)
assert tm, "TYPES literal not found"
types_js = "JSON.stringify(" + tm.group(1) + ")"
types = json.loads(ctx.eval(types_js))
for tid, bat in batteries.items():
    t = types[tid]
    assert t["battery"] == bat, f"{tid} battery {t['battery']} != {bat}"
    assert len(t["desc"]) >= 3, f"{tid} desc too short"
    assert len(t["signals"]) == 3, f"{tid} signals != 3"
    assert len(t["tips"]) == 3, f"{tid} tips != 3"
    assert t["buddy"] in types and t["caution"] in types, f"{tid} bad buddy/caution"
    assert t["buddy"] != tid and t["caution"] != tid, f"{tid} buddy/caution self-ref"
    print(f"  {tid}: {t['name']} / {t['battery']}% / {t['role']} / buddy={t['buddy']} caution={t['caution']}")
print("[OK] TYPES data integrity (battery numbers, 3 signals, 3 tips, buddy/caution valid)")

# OG + placeholder checks
for needle in ['property="og:title"', 'property="og:description"', 'property="og:type"', 'property="og:url"',
               '?result=', 'AD SLOT']:
    assert needle in src, f"missing {needle} in burnout-test"
hub = (ROOT / "index.html").read_text(encoding="utf-8")
for needle in ['property="og:title"', 'property="og:description"', 'property="og:type"', 'property="og:url"',
               './burnout-test/', './ai-match-test/', '다음 테스트', '돈·소비 성향', '인간관계 에너지', 'AD SLOT']:
    assert needle in hub, f"missing {needle} in hub"
print("[OK] meta tags, hub links, upcoming cards, ad placeholders present")
print("\nALL CHECKS PASSED")
