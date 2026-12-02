"""Reproduce the new 日/ち exposure and check a bounded, existing-card repair."""
import copy
import json
import random
import subprocess
from pathlib import Path

import n1lib
import reading_exposure as exposure
import reading_options as ro

root = Path.cwd()
files = Path(__file__).parent
ledger = json.loads((root / "docs/n1-sources/batch-182-progress.json").read_bytes())
current = {ch: meta for ch, (meta, _) in n1lib.load_cards()[0].items()}
baseline = subprocess.check_output(["git", "show", ledger["baseCommit"] + ":kanji/日.md"]).decode("utf-8")
before, _ = n1lib.parse(baseline.replace("\r\n", "\n"))
assert before["distractors"] == ["月", "口"]
after = copy.deepcopy(before)
after["distractors"] = ["月", "口", "目"]
assert "starter" in current["目"]["tags"]
new = set(ledger["membership"])
states = {
    "accepted-base": {ch: meta for ch, meta in current.items() if ch not in new},
    "initial-draft": copy.deepcopy(current),
    "proposed-repair": copy.deepcopy(current),
}
states["accepted-base"]["日"] = before
states["initial-draft"]["日"] = before
states["proposed-repair"]["日"] = after
rows = []
for state, metadata in states.items():
    cards = [exposure.PCard(ch, meta) for ch, meta in metadata.items()]
    target = next(card for card in cards if card.kanji == "日")
    starter = [card for card in cards if "starter" in card.tags]
    contexts = {"All": cards, "Starter": starter}
    for holder in sorted(new & metadata.keys()):
        contexts["Starter+" + holder] = starter + [next(card for card in cards if card.kanji == holder)]
    for label, pool in contexts.items():
        by_id = {card.kanji: card for card in pool}
        for kind in ro.KINDS:
            for prompt in target.quiz_readings(kind):
                reachable = exposure.reach(target, kind, ro.key(prompt), pool, ro.excluded_keys(target))
                sampled = set()
                for seed in range(100):
                    options = ro.question(target, kind, pool, by_id, random.Random(seed),
                                          ro.key(prompt), ro.excluded_keys(target))
                    assert len(options) == len(set(options)) == 3
                    assert set(options) <= reachable["reachable"]
                    sampled.update(options)
                rows.append({
                    "state": state, "pool": label, "kind": kind, "prompt": prompt,
                    "reachableWrongKeys": sorted(reachable["reachable"]),
                    "attestedCollisions": sorted({"ち", "んち"} & reachable["reachable"]),
                    "observedWrongKeys": sorted(sampled), "seeds": 100,
                })
                if state == "proposed-repair":
                    assert not {"ち", "んち"} & reachable["reachable"], (kind, prompt, label)
baseline_rows = {(row["pool"], row["kind"], row["prompt"]): row for row in rows if row["state"] == "accepted-base"}
original = []
for row in rows:
    if row["state"] != "initial-draft":
        continue
    pool = "All" if row["pool"] == "All" else "Starter"
    old = baseline_rows[pool, row["kind"], row["prompt"]]
    row["newlyExposed"] = sorted(set(row["attestedCollisions"]) - set(old["attestedCollisions"]))
    if row["newlyExposed"]:
        original.append(row)
assert len(original) == 1 and original[0]["pool"] == "Starter+痴" and original[0]["prompt"] == "ニチ", original
record = {
    "baseCommit": ledger["baseCommit"], "target": "日", "sourceFamily": "2856786",
    "sourceFinding": "Modern colloquial suffix/counter readings んち and ち, not nanori or an archaic-only reconstruction.",
    "change": {"before": ["月", "口"], "after": ["月", "口", "目"]},
    "reason": "目 is already a Starter visual comparison in 日's body. Its two on readings fill the third curated slot without opening fallback to the new 痴/チ holder. Full source and quiz reading arrays remain unchanged.",
    "checks": rows,
    "limits": "Exact bounded Python reachability and 100 samples per case, not native execution or arbitrary user-built subsets without 目.",
}
(files / "b182-day-regression.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"checks": len(rows), "sampledDraws": 100 * len(rows), "originalCollisions": original,
                  "proposedRepairCollisions": 0}, ensure_ascii=False))
