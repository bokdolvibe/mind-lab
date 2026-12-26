#!/usr/bin/env python3
"""Verify pizzaschool-survey ('나의 최애 피자스쿨의 피자는?'): JS syntax, data integrity, exhaustive reachability, SHOW_STATS=false wiring."""
import re, json, sys
from pathlib import Path
import quickjs

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "pizzaschool-survey" / "index.html"
src = HTML.read_text(encoding="utf-8")

TYPE_IDS = ["goguma", "potato", "bulgogi", "classic", "premium"]
LOGGER_URL = "https://script.google.com/macros/s/AKfycbxb_VBTlTIirTYSj_rx-yPqIe169V8w_ZKWAaKGWkMUBGFUbKY1youqv3e6DWEyVwv6FA/exec"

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
if '*/' in scoring:
    scoring = scoring.split('*/', 1)[1]
scoring = re.sub(r"/\*\s*$", "", scoring)

JS_CHECK = """
(function(){
  var out = {errors: [], counts: {}, examples: {}, total: 0, archCounts: {}};
  var ids = ['goguma','potato','bulgogi','classic','premium'];
  var qCount = QUESTIONS.length;
  if (qCount !== 5) out.errors.push('questions != 5: ' + qCount);
  QUESTIONS.forEach(function(q, qi){
    if (!q.chip || !q.q) out.errors.push('missing chip/q at ' + qi);
    if (q.options.length !== 4) out.errors.push('q' + qi + ' has ' + q.options.length + ' options');
    q.options.forEach(function(o, oi){
      if (ids.indexOf(o.arch) === -1) out.errors.push('unknown arch ' + o.arch + ' at q' + qi + ' o' + oi);
      if (!o.text || !o.emoji) out.errors.push('missing text/emoji at q' + qi + ' o' + oi);
      out.archCounts[o.arch] = (out.archCounts[o.arch]||0) + 1;
    });
  });
  ids.forEach(function(t){ if (out.archCounts[t] !== 4) out.errors.push('type ' + t + ' appears ' + (out.archCounts[t]||0) + ' times (expected 4)'); });
  var total = Math.pow(4, qCount);
  ids.forEach(function(t){ out.counts[t] = 0; });
  for (var i = 0; i < total; i++) {
    var x = i, ans = [];
    for (var q = 0; q < qCount; q++) { ans.push(x % 4); x = Math.floor(x / 4); }
    var r = scoreAnswers(ans);
    if (!out.counts.hasOwnProperty(r)) { out.errors.push('unknown result ' + r); break; }
    out.counts[r]++;
    if (!out.examples[r]) out.examples[r] = ans.slice();
  }
  out.total = total;
  out.unreachable = ids.filter(function(t){ return !out.counts[t]; });
  // classify() direct edge check: every type wins its own pure-5 count
  ids.forEach(function(t){
    var c = {goguma:0,potato:0,bulgogi:0,classic:0,premium:0};
    c[t] = 5;
    if (classify(c) !== t) out.errors.push('classify pure-5 failed for ' + t);
  });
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
    print(f"  {t:9s} {c:>6,} combos  ({pct:5.1f}%)  example={data['examples'].get(t)}")
if data["unreachable"]:
    print("[FAIL] unreachable types:", data["unreachable"])
    sys.exit(1)
assert data["total"] == 1024, f"expected 4^5=1024 combos, got {data['total']}"
print("[OK] all 5 result types reachable across 4^5 = 1,024 combinations")

# --- 3. static checks on TYPES & HTML structure ---
for tid in TYPE_IDS:
    assert f"{tid}:" in src, f"TYPES missing {tid}"

tm = re.search(r"var TYPES = (\{.*?\n    \});", main_script, flags=re.S)
assert tm, "TYPES literal not found"
types = json.loads(ctx.eval("JSON.stringify(" + tm.group(1) + ")"))
assert list(types.keys()) == TYPE_IDS, f"TYPES keys {list(types.keys())}"
for tid in TYPE_IDS:
    t = types[tid]
    assert 40 <= t["match"] <= 100, f"{tid} match out of range: {t['match']}"
    assert len(t["desc"]) >= 3, f"{tid} desc too short"
    assert len(t["signals"]) == 3, f"{tid} signals != 3"
    assert len(t["tips"]) == 3, f"{tid} tips != 3"
    assert len(t["tags"]) == 3, f"{tid} tags != 3"
    assert re.fullmatch(r"#[0-9A-Fa-f]{6}", t["accent"]), f"{tid} bad accent"
    assert re.fullmatch(r"#[0-9A-Fa-f]{6}", t["soft"]), f"{tid} bad soft"
    assert t["buddy"] in types and t["caution"] in types, f"{tid} bad buddy/caution"
    assert t["buddy"] != tid and t["caution"] != tid, f"{tid} buddy/caution self-ref"
    print(f"  {tid:9s}: {t['name']} / {t['match']}% / {t['role']} / buddy={t['buddy']} caution={t['caution']}")
print("[OK] TYPES data integrity (match numbers, 3 signals, 3 tips, 3 tags, buddy/caution valid)")

# --- 4. logger / stats wiring + SHOW_STATS=false rule ---
assert LOGGER_URL in src, "LOGGER_URL mismatch"
assert "test_id: 'pizzaschool-survey'" in src, "logger test_id missing"
assert "source: 'github-pages'" in src, "source missing"
assert "LOGGER_URL + '?test_id=pizzaschool-survey'" in src, "stats GET url missing"
assert "var TYPE_ORDER = ['goguma', 'potato', 'bulgogi', 'classic', 'premium'];" in src, "TYPE_ORDER mismatch"
assert "STATS_TIMEOUT_MS = 6000" in src, "stats timeout != 6000"
assert "var SHOW_STATS = false;" in src, "SHOW_STATS=false toggle missing"
assert src.count("if (!SHOW_STATS) { hideStats(); return; }") == 2, "SHOW_STATS guard must sit in requestStats + renderStats"
assert "if (!SHOW_STATS) { hideStats(); return; }" in main_script, "SHOW_STATS guard not in main script"
assert "function logResult(typeId)" in main_script and "method: 'POST'" in main_script, "logResult POST missing"
for leftover in ("burnout-test", "번아웃", "ai-match-test", "estate-40b-survey", "banpo124-survey", "현금화 자유도", "40억 부동산", "노후 부동산", "반포124", "청약", "디에이치반포"):
    assert leftover not in src, f"leftover template string: {leftover}"
assert "__PICKLAB_PIZZASCHOOL__" in src, "debug export name missing"
print("[OK] logger POST wired (test_id=pizzaschool-survey) + SHOW_STATS=false guard on stats GET")

# --- 5. no source attribution / press names in the test page ---
for banned in ("OSEN", "뉴스1", "중앙일보", "조선일보", "서울신문", "머니투데이", "기자", "출처:", "레코드 매거진", "유튜브", "youtu.be", "youtube"):
    assert banned not in src, f"source attribution string found: {banned}"
print("[OK] no press/source attribution strings in test page")

# --- 6. meta / hub / neutral disclaimer checks ---
for needle in ['property="og:title"', 'property="og:description"', 'property="og:type"', 'property="og:url"',
               'property="og:image"', 'https://bokdolvibe.github.io/pick-lab/pizzaschool-survey/', '?result=',
               'AD SLOT', '피자스쿨의 공식 테스트가 아닙니다', '나의 최애 피자스쿨의 피자는?', '피자 최애 지수',
               '5문항', '약 30초', '고구마피자', '포테이토피자', '불고기피자', '페퍼로니피자', '아이리쉬포테이토피자',
               '직화홀릭바이트피자', '10,900원', '11,900원', '8,900원', '12,900원', '14,900원']:
    assert needle in src, f"missing {needle} in pizzaschool-survey"
assert src.count('피자스쿨의 공식 테스트가 아닙니다') == 2, "disclaimer must appear on start + result screens"
hub = (ROOT / "index.html").read_text(encoding="utf-8")
for needle in ['property="og:title"', 'property="og:description"', 'property="og:type"', 'property="og:url"',
               './burnout-test/', './ai-match-test/', './estate-40b-survey/', './banpo124-survey/', './pizzaschool-survey/',
               '다음 테스트', 'AD SLOT', '나에게 맞는', '40억 부동산이 있다면', '34억 반포124 청약', '나의 최애', '피자스쿨 최애 메뉴']:
    assert needle in hub, f"missing {needle} in hub"
print("[OK] meta tags, hub links (TEST 01 + TEST 02 + TEST 03 + TEST 04 + TEST 05), neutral disclaimer present")
print("\nALL CHECKS PASSED")
