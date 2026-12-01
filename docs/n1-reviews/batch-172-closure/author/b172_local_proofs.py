"""Reproduce baseline-only lint omissions and exact draft stroke/character checks."""
import hashlib
import json
import subprocess
from pathlib import Path
import n1lib
import n1_batch_tool as lint
import reading_exposure as exposure
import reading_options as ro

root = Path.cwd()
files = Path(__file__).parent
ledger = json.loads((root / "docs" / "n1-sources" / "batch-172-progress.json").read_bytes())
base = ledger["baseCommit"]
kc, wc = n1lib.load_cards()
index = {r["kanji"]: r for r in json.loads((root / "docs" / "n1-sources" / "source-index.json").read_bytes())}
titles = {}
for ch, (fm, _) in kc.items():
    title = fm["title"].strip().lower()
    assert title not in titles, (title, ch, titles.get(title))
    titles[title] = ch
jm = n1lib.build_jmdict_cache()
report = lint.Report()
for ch in ledger["membership"]:
    lint.lint_kanji(report, ch, index, kc, wc, titles, jm)
new_words = sorted({row["article"][6:-3] for row in ledger["supportMappings"]})
for word in new_words:
    lint.lint_word(report, word, kc, wc, jm)
assert not report.errors, report.errors
baseline = []
for ch in dict.fromkeys(row["kanji"] for row in ledger["supplementaryMappings"]):
    name = f"kanji/{ch}.md"
    before = subprocess.check_output(["git", "show", base + ":" + name]).decode("utf-8")
    current = (root / name).read_text("utf-8")
    def missing(text):
        rows = [r[0].strip(" *`") for r in lint.reading_rows(text)]
        return [r for r in kc[ch][0]["onyomi"] + kc[ch][0]["kunyomi"]
                if r not in rows and r.strip("-") not in [s.strip("-") for s in rows]]
    left, right = missing(before), missing(current)
    assert left == right, ch
    if left:
        baseline.append(dict(article=name, baselineMissing=left, draftMissing=right))
assert sum(len(row["baselineMissing"]) for row in baseline) == 10
pin = json.loads((root / "docs" / "n1-source-snapshot.json").read_bytes())["kanjivg"]
converter = hashlib.sha256((root / "tools" / "generate_strokes.py").read_bytes().replace(b"\r\n", b"\n")).hexdigest()
assert converter == pin["converter"]["normalizedSha256"]
stroke_rows = json.loads((root / "docs" / "n1-sources" / "batch-172-stroke-evidence.json").read_bytes())
for row in stroke_rows:
    assert row["converterNormalizedSha256"] == converter and row["revision"] == pin["revision"]
    assert hashlib.sha256((root / "strokes" / (row["kanji"] + ".json")).read_bytes()).hexdigest() == row["runtimeSha256"]
new_paths = [f"kanji/{ch}.md" for ch in ledger["membership"]] + [f"words/{w}.md" for w in new_words]
rare = []
for name in new_paths:
    for ch in sorted(set((root / name).read_text("utf-8"))):
        if any(lo <= ord(ch) <= hi for lo, hi in [(0x2E80, 0x2FDF), (0x3400, 0x4DBF), (0xF900, 0xFAFF), (0x20000, 0x2FFFF)]):
            rare.append(dict(article=name, character=ch, codepoint=f"U+{ord(ch):04X}"))
assert not rare, rare
pool = [exposure.PCard(ch, fm) for ch, (fm, _) in kc.items()]
target = next(c for c in pool if c.kanji == "挑")
starter = exposure.starter_pool([c for c in pool if "starter" in c.tags], target)
reachable = {}
for name, group in (("full", pool), ("starter-plus-target", starter)):
    result = exposure.reach(target, "on", ro.key("チョウ"), group, ro.excluded_keys(target))
    reachable[name] = sorted(result["reachable"])
    assert "とう" not in result["reachable"]
record = dict(base=base, newArticleLintErrors=report.errors, newArticleLintWarnings=report.warnings,
              unchangedBaselineOmissions=baseline,
              frozenConverterNormalizedSha256=converter, tenRuntimeStrokeHashesMatchPinnedConversion=True,
              newArticleRareHanCharacters=rare,
              correctedChallengeWrongReadings=reachable,
              staticReadingOptionsFlag="The retained reading_options.analyse sets need=3 without subtracting filled curated slots and unions its fallback tiers into allowed. Its トウ flag is a conservative superset, not a drawable option here; the actual reach model above closes all three slots in both pools.",
              limits="The exact reading-row check is shared with the retained linter. This distinguishes unchanged omissions; it is not approval of those older cards or an Android/native-speaker test.")
(files / "b172-local-proofs.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps(record, ensure_ascii=False, indent=2))
