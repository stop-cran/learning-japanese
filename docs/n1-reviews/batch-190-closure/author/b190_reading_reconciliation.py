"""Reproduce the two saved drafts and enumerate the corrected Sai cases."""
from pathlib import Path
import hashlib
import json

import n1lib
import reading_exposure as exposure
import reading_options as ro

root = Path.cwd()
files = Path(__file__).parent
kc, _ = n1lib.load_cards()
cards = [exposure.PCard(ch, meta) for ch, (meta, _) in kc.items()]
by_id = {card.kanji: card for card in cards}
starter = [card for card in cards if "starter" in card.tags]
target = by_id["衰"]
assert target.distractors == ["日", "中", "口"]
assert set(target.distractors) <= {card.kanji for card in starter}
targets = {"current": target}
bindings = {}
for label in ("initial", "first-correction"):
    record = json.loads((files / f"b190-author-draft-{label}.json").read_bytes())
    data = (files / f"b190-author-draft-{label}" / "kanji" / "衰.md").read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    assert digest == record["files"]["kanji/衰.md"]
    meta, _ = n1lib.parse(data.decode("utf-8").replace("\r\n", "\n"))
    targets[label] = exposure.PCard("衰", meta)
    bindings[label] = digest
assert targets["initial"].distractors == ["哀", "衣", "裏"]
assert targets["first-correction"].distractors == ["表", "衣", "裏"]
holders = [card for card in cards if card.kanji != "衰"
           and any(key == "さい" for _, key in card.usable("on"))]
assert len(holders) == 23
cases = exposure.pools_of(cards) + [("Starter", starter)]
cases += [("Starter-plus-" + holder.kanji, starter + [holder]) for holder in holders]
rows = []
for label, pool in cases:
    row = {"pool": label, "states": {}}
    for state, current in targets.items():
        group = [card for card in pool if card.kanji != "衰"] + [current]
        result = exposure.reach(current, "on", "すい", group, ro.excluded_keys(current))
        row["states"][state] = {
            "saiDrawable": "さい" in result["reachable"],
            "curatedCards": result["curated_cards"],
            "outcomes": result["outcomes"], "deficits": result["deficits"],
            "reachableWrongKeys": sorted(result["reachable"]),
        }
        if state == "current":
            assert not row["states"][state]["saiDrawable"]
            assert set(result["deficits"]) == {0}, (label, result)
    rows.append(row)
assert all(row["states"]["initial"]["saiDrawable"] for row in rows[:2])
assert not any(row["states"]["first-correction"]["saiDrawable"] for row in rows[:3])
assert sum(row["states"]["first-correction"]["saiDrawable"] for row in rows[3:]) == 21
_, curated, _, fallback = ro.analyse(target, "on", "すい", cards, by_id, ro.excluded_keys(target))
approximate = set(curated) | {key for _, tier in fallback for key in tier}
assert "さい" in approximate
native = json.loads((files / "b190-native-source.json").read_bytes())
assert all(row["normalizedIdentical"] for row in native["files"])
record = {
    "batch": 190, "nativeRevision": native["revision"],
    "savedDraftHashes": bindings,
    "currentArticleSha256": hashlib.sha256((root / "kanji" / "衰.md").read_bytes()).hexdigest(),
    "holders": [card.kanji for card in holders], "cases": rows,
    "approximateFallbackIncludesSai": True,
    "explanation": "reading_options.analyse always reserves three fallback-tier slots; exposure.reach enumerates the curated step first and only uses its actual deficits. Every corrected outcome fills all three slots in these pools. Keep the raw approximate diagnostic; do not describe it as a passing raw check.",
    "limits": "Retained Python ports checked against current native source bytes, not native execution or arbitrary-pool certification. Supplementaryサイ remains valid; frozen metadata and selected readings are unchanged.",
}
(files / "b190-reading-reconciliation.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"cases": len(rows), "holders": len(holders),
                  "firstCorrectionOneHolderHits": 21, "currentHits": 0,
                  "retainedApproximateDiagnostic": "衰/サイ"}))
