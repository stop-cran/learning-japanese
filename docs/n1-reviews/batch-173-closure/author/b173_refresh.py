"""Refresh draft option records from the actual B173 cards."""
import json
from pathlib import Path
import n1lib
import reading_options as ro

root = Path.cwd()
path = root / "docs" / "n1-sources" / "batch-173-progress.json"
ledger = json.loads(path.read_bytes())
kc, wc = n1lib.load_cards()
for ch in ledger["membership"]:
    fm, _ = kc[ch]
    ledger["quizAudit"][ch] = {
        "title": fm["title"], "distractors": fm["distractors"],
        "labels": [kc[c][0]["title"] for c in fm["distractors"]],
    }
ledger["kanjiQuizAudit"]["directExclusions"] = [
    {"kanji": ch, "exclude": kc[ch][0].get("quiz_exclusions", [])}
    for ch in ledger["membership"]
]
ledger["kanjiQuizAudit"]["preReviewCorrections"] = [
    "Initial exposure found non-name one-holder Starter-padding cases: 控/つげる from 告, 携/はなれる from 放 or 離, and 摂/かわる from 代 or 変. Curated alternatives were changed, retaining the closer look-alikes in prose. See the corrected reachability run for outcomes.",
    "Mirrored 排/撤 and 搬/携 exclusions are declared on one side only. 搬/持 was removed: holding/having is not itself conveying/transporting. Related semantic comparisons were added without claiming unrestricted interchangeability.",
]
projection = []
for ch in ledger["membership"]:
    fm = kc[ch][0]
    card = ro.Card(ch, fm)
    projection.append({
        "kanji": ch, "quizOnyomi": fm["quizOnyomi"],
        "onKeys": [ro.key(r) for r in card.quiz_readings("on")],
        "quizKunyomi": fm["quizKunyomi"],
        "kunKeys": [ro.key(r) for r in card.quiz_readings("kun")],
    })
assert projection == ledger["curatedProjection"]
raw = sum(len(r["quizOnyomi"]) + len(r["quizKunyomi"]) for r in projection)
keys = sum(len(r["onKeys"]) + len(r["kunKeys"]) for r in projection)
assert raw == 17 and keys == 15
path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"selectedRawReadings": raw, "selectedQuizKeys": keys,
                  "updatedOptionRecords": len(ledger["quizAudit"])}, ensure_ascii=False))
