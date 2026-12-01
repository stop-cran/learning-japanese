"""Compare B178's exact retained baseline rather than inheriting older batch counts."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_local_proofs.py").read_text("utf-8").replace("b173", "b178").replace("batch-173", "batch-178")
start = source.index("assert removed_warnings ==")
end = source.index("\npin =", start)
source = source[:start] + '''print(json.dumps({"removedBaselineWarnings": removed_warnings,
    "baselineCounts": {label: {key: len(rows) for key, rows in result.items()}
                       for label, result in baseline_reports.items()}}, ensure_ascii=False))
assert removed_warnings == [
    "kanji/安.md: no Metadata: line",
    "kanji/空.md: no Metadata: line", "kanji/費.md: no Metadata: line"], removed_warnings
''' + source[end:]
start = source.index("for ch, forbidden, holders in ")
end = source.index("\nrecord =", start)
source = source[:start] + '''
target = by_id["浸"]
old = exposure.PCard("浸", {**kc["浸"][0], "distractors": ["侵", "寝", "帰"]})
for raw in target.quiz_readings("kun"):
    for label, current, previous in [
        ("full", pool, [old if c.kanji == "浸" else c for c in pool]),
        ("starter-plus-target", exposure.starter_pool(starter, target), exposure.starter_pool(starter, old)),
        ("starter-plus-target-plus-貸", exposure.starter_pool(starter, target) + [by_id["貸"]],
         exposure.starter_pool(starter, old) + [by_id["貸"]]),
    ]:
        before = exposure.reach(old, "kun", ro.key(raw), previous, ro.excluded_keys(old))
        after = exposure.reach(target, "kun", ro.key(raw), current, ro.excluded_keys(target))
        assert "かす" not in after["reachable"], (raw, label)
        regressions.append({"target": "浸", "prompt": raw, "pool": label, "attestedKey": "かす",
                            "beforeDrawable": "かす" in before["reachable"], "afterDrawable": False,
                            "reachableWrongKeys": sorted(after["reachable"]), "curatedDeficits": after["deficits"]})
assert any(row["beforeDrawable"] for row in regressions)
''' + source[end:]
source = source.replace('"unchangedBaselineErrors": 15, "unchangedBaselineWarnings": 31,',
                        '"unchangedBaselineErrors": len(baseline_reports["draft"]["errors"]), "unchangedBaselineWarnings": len(baseline_reports["draft"]["warnings"]),')
exec(compile(source, str(files / "b178-local-proofs-effective.py"), "exec"))
