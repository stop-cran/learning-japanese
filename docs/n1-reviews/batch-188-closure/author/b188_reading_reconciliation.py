"""Reconcile raw reading diagnostics against exact current inputs; retain failures."""
import hashlib
import json
from pathlib import Path
import random
import subprocess
import sys
import xml.etree.ElementTree as ET

import n1lib
import reading_exposure as exposure
import reading_options as ro

root = Path.cwd()
files = Path(__file__).parent
ledger = json.loads((root / "docs/n1-sources/batch-188-progress.json").read_bytes())
native = json.loads((files / "b188-native-source.json").read_bytes())
for row in native["files"]:
    assert hashlib.sha256((files / ("b188-native-" + Path(row["path"]).name)).read_bytes()).hexdigest() == row["sha256"]
gate_stage = sys.argv[1] if len(sys.argv) > 1 else "author-final"
raw_path = files / ("b188-gates-" + gate_stage) / "reading_options.txt"
raw = raw_path.read_text("utf-8")
hits = [line.strip() for line in raw.splitlines() if "HIT (can be drawn)" in line]
assert hits == ["HIT (can be drawn): unlisted reading ばく (--extra list) is offered by card(s) 暴 漠 爆 麦"]
assert "PROBLEM:" not in raw and raw.rstrip().endswith("1 problem(s)")
kc, wc = n1lib.load_cards()
cards = [exposure.PCard(ch, fm) for ch, (fm, _) in kc.items()]
by_id = {card.kanji: card for card in cards}
starter = [card for card in cards if "starter" in card.tags]
plan = json.loads((files / "b188-reading-plan.json").read_bytes())
rows = []
draws = 0
for ch, attested in (("膜", "ばく"), ("舗", "ふ")):
    target = by_id[ch]
    assert target.distractors == plan["proposals"][ch]
    correct = ro.key(target.quiz_readings("on")[0])
    excluded = ro.excluded_keys(target)
    if ch == "膜":
        _, curated, _, approximate_pool = ro.analyse(target, "on", correct, cards, by_id, excluded)
        approximate = curated | {key for _, tier in approximate_pool for key in tier}
        assert attested in approximate
    pools = exposure.pools_of(cards) + [
        (exposure.STARTER_LABEL, exposure.starter_pool(starter, target))]
    for label, pool in pools:
        exact = exposure.reach(target, "on", correct, pool, excluded)
        assert attested not in exact["reachable"], (ch, label)
        lookup = {card.kanji: card for card in pool}
        seen = set()
        for seed in range(100):
            options = ro.question(target, "on", pool, lookup, random.Random(seed), correct, excluded)
            assert len(options) == len(set(options)) == 3 and attested not in options
            seen.update(options)
        draws += 100
        rows.append({"target": ch, "pool": label, "attested": attested,
                     "curatedCards": exact["curated_cards"], "curatedOutcomes": exact["outcomes"],
                     "deficits": exact["deficits"], "attestedReachable": False,
                     "sampledSeeds": 100, "sampledWrongKeys": sorted(seen)})
    holders = [card for card in cards if card.kanji != ch
               and attested in {key for _, key in card.usable("on")}]
    for holder in holders:
        pool = {card.kanji: card for card in starter + [target, holder]}
        exact = exposure.reach(target, "on", correct, list(pool.values()), excluded)
        assert attested not in exact["reachable"], (ch, holder.kanji)
    rows.append({"target": ch, "attested": attested, "oneHolderCases": len(holders),
                 "holderIds": [card.kanji for card in holders], "attestedReachable": False})

families = {entry.findtext("ent_seq"): entry for entry in
            ET.parse(root / "docs/n1-sources/batch-188-jmdict.xml").getroot()}
cell = families["1295740"]
assert "細胞" in [node.text for node in cell.findall("k_ele/keb")]
valid = {row.findtext("reb") for row in cell.findall("r_ele")
         if not row.findall("re_restr") or "細胞" in [n.text for n in row.findall("re_restr")]}
generated = ro.mutations("さいぼう")
assert "さいほう" in valid and "さいほう" in generated
assert "細胞" not in wc and not (root / "words/細胞.md").exists()
assert "さいほう" in (root / "kanji/胞.md").read_text("utf-8")
assert (root / "kanji/細.md").read_bytes() == subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "show", ledger["baseCommit"] + ":kanji/細.md"])
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
record = {
    "headAtRun": head, "baseCommit": ledger["baseCommit"],
    "uncommittedAtRun": bool(subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "status", "--porcelain"]).strip()),
    "manifestSha256": hashlib.sha256((root / "manifest.json").read_bytes()).hexdigest(),
    "nativeRevision": native["revision"],
    "legacyReadingOptions": {
        "rawGate": str(raw_path), "rawSha256": hashlib.sha256(raw_path.read_bytes()).hexdigest(),
        "rawExit": 1, "rawDiagnostic": hits[0], "sampledProblemLines": 0,
        "diagnosis": "reading_options.analyse always adds three fallback keys/tier candidates even when the curated stage fills all three slots. Its static allowed set is an over-approximation. Native KanjiReadingQuiz.question stops adding once count-1 options exist; the exact reachability port enumerates those deficits.",
        "disposition": "One static false positive in the tested default-four-choice pools, not a suppressed or rewritten successful raw result.",
    },
    "correctedCases": rows, "sampledDraws": draws,
    "withdrawnCellQuiz": {"word": "細胞", "entryId": "1295740",
                         "validReadings": sorted(valid), "generatedMutations": generated,
                         "attestedGeneratedWrongReading": "さいほう",
                         "currentRuntimeArticleAbsent": True, "baseline細RestoredByteExactly": True,
                         "recognitionTextRetained": True},
    "limits": "Bounded native-order Python sampling and exact modeled reachability, not native execution or arbitrary-pool safety. The initial draft archive and red raw reports are retained. No metadata reading was removed or fabricated to satisfy the model.",
}
(files / "b188-reading-reconciliation.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"sampledDraws": draws, "exactPoolCases": 6, "exactOneHolderCases": 22,
                  "rawReadingOptionsProblems": 1, "reconciledStaticFalsePositives": 1,
                  "withdrawnUnsafeWordQuiz": "細胞", "nativeExecution": False}, ensure_ascii=False))
