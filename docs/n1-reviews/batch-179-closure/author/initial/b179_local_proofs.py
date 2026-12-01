"""Compare B179 against its exact accepted base and check new artifacts."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_local_proofs.py").read_text("utf-8").replace("b173", "b179").replace("batch-173", "batch-179")
start = source.index("assert removed_warnings ==")
end = source.index("\npin =", start)
source = source[:start] + '''print(json.dumps({"removedBaselineWarnings": removed_warnings,
    "baselineCounts": {label: {key: len(rows) for key, rows in result.items()}
                       for label, result in baseline_reports.items()}}, ensure_ascii=False))
assert removed_warnings == ["kanji/交.md: no Metadata: line", "kanji/付.md: no Metadata: line", "kanji/女.md: no Metadata: line", "kanji/流.md: no Metadata: line", "kanji/生.md: no Metadata: line"], removed_warnings
''' + source[end:]
start = source.index("for ch, forbidden, holders in ")
end = source.index("\nrecord =", start)
source = source[:start] + '''
target = by_id["漆"]
old = exposure.PCard("漆", {**kc["漆"][0], "distractors": ["様", "桟", "泉"]})
for kind in ro.KINDS:
    for raw in target.quiz_readings(kind):
        forbidden = {"しち"} if kind == "on" else {"なな"}
        groups = [("full", pool), ("starter-plus-target", exposure.starter_pool(starter, target))]
        for holder in ["七", "質"]:
            small = exposure.starter_pool(starter, target)
            if holder not in {card.kanji for card in small}:
                small += [by_id[holder]]
            groups.append(("starter-plus-target-plus-" + holder, small))
        for label, current in groups:
            previous = [old if card.kanji == "漆" else card for card in current]
            before = exposure.reach(old, kind, ro.key(raw), previous, ro.excluded_keys(old))
            after = exposure.reach(target, kind, ro.key(raw), current, ro.excluded_keys(target))
            assert not forbidden & after["reachable"], (kind, raw, label)
            for key in sorted(forbidden):
                regressions.append({"target": "漆", "kind": kind, "prompt": raw, "pool": label,
                                    "attestedKey": key, "beforeDrawable": key in before["reachable"],
                                    "afterDrawable": False, "reachableWrongKeys": sorted(after["reachable"]),
                                    "curatedDeficits": after["deficits"]})
assert any(row["attestedKey"] == "しち" and row["beforeDrawable"] for row in regressions)
''' + source[end:]
source = source.replace('"unchangedBaselineErrors": 15, "unchangedBaselineWarnings": 31,',
                        '"unchangedBaselineErrors": len(baseline_reports["draft"]["errors"]), "unchangedBaselineWarnings": len(baseline_reports["draft"]["warnings"]),')
exec(compile(source, str(files / "b179-local-proofs-effective.py"), "exec"))
