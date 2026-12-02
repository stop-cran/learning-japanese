"""Compare B180's affected content with exact accepted-base blobs."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_local_proofs.py").read_text("utf-8").replace("b173", "b180").replace("batch-173", "batch-180")
source = source.replace(
    'reused_k = list(dict.fromkeys(r["kanji"] for r in ledger["supplementaryMappings"]))',
    'reused_k = list(dict.fromkeys(r["article"][6:-3] for r in ledger["changedReusedPassages"] if r["article"].startswith("kanji/")))')
start = source.index("assert removed_warnings ==")
end = source.index("\npin =", start)
source = source[:start] + '''print(json.dumps({"removedBaselineWarnings": removed_warnings,
    "baselineCounts": {label: {key: len(rows) for key, rows in result.items()}
                       for label, result in baseline_reports.items()}}, ensure_ascii=False))
''' + source[end:]
start = source.index("for ch, forbidden, holders in ")
end = source.index("\nrecord =", start)
source = source[:start] + '''
cases = [
    ("漸", "on", "ざん", ["暫", "残"], ["近", "斥", "新"]),
    ("潟", "kun", "がら", ["柄"], ["渇", "喝", "泌"]),
    ("爵", "on", "さく", list("作冊削搾数昨策索"), ["覚", "受", "愛"]),
    ("坊", "on", "ぼん", ["煩"], base_k["坊"][0]["distractors"]),
    ("納", "on", "ろ", ["炉"], base_k["納"][0]["distractors"]),
]
observed_before = set()
for ch, kind, forbidden, holders, original_choices in cases:
    target = by_id[ch]
    original = exposure.PCard(ch, {**kc[ch][0], "distractors": original_choices})
    for raw in target.quiz_readings(kind):
        groups = [("full", pool), ("starter-plus-target", exposure.starter_pool(starter, target))]
        for holder in holders:
            small = exposure.starter_pool(starter, target)
            if holder not in {card.kanji for card in small}:
                small += [by_id[holder]]
            groups.append(("starter-plus-target-plus-" + holder, small))
        for label, group in groups:
            old_group = [original if card.kanji == ch else card for card in group]
            old = exposure.reach(original, kind, ro.key(raw), old_group, ro.excluded_keys(original))
            current = exposure.reach(target, kind, ro.key(raw), group, ro.excluded_keys(target))
            assert forbidden not in current["reachable"], (ch, raw, label, forbidden)
            if forbidden in old["reachable"]:
                observed_before.add(ch)
            regressions.append({
                "target": ch, "kind": kind, "prompt": raw, "pool": label,
                "attestedKey": forbidden, "nameOnly": ch in ("潟", "納"),
                "beforeDrawable": forbidden in old["reachable"], "afterDrawable": False,
                "beforeCurated": original_choices, "afterCurated": target.distractors,
                "beforeDefinition": "Original author/base curation in the current expanded pool; a named counterfactual, not an earlier entire committed tree.",
                "reachableWrongKeys": sorted(current["reachable"]), "curatedDeficits": current["deficits"]
            })
assert observed_before == {row[0] for row in cases}, observed_before
''' + source[end:]
source = source.replace('"unchangedBaselineErrors": 15, "unchangedBaselineWarnings": 31,',
                        '"unchangedBaselineErrors": len(baseline_reports["draft"]["errors"]), "unchangedBaselineWarnings": len(baseline_reports["draft"]["warnings"]),')
exec(compile(source, str(files / "b180-local-proofs-effective.py"), "exec"))
