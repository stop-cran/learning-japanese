"""Reproduce the two 盲 failures and test a bounded Starter-safe correction."""
import hashlib
import json
import random
from pathlib import Path

import n1lib
import reading_exposure as exposure
import reading_options as ro

root = Path.cwd()
files = Path(__file__).parent
kc, _ = n1lib.load_cards()
initial_bytes = (files / "b183-initial-runtime-draft/kanji/盲.md").read_bytes()
initial = n1lib.parse(initial_bytes.decode("utf-8").replace("\r\n", "\n"))[0]
first = {**kc["盲"][0], "distractors": ["育", "音", "背"]}
final = {**kc["盲"][0], "distractors": ["目", "日", "白"]}
states = {"initialCapturedTarget": initial, "firstCorrection": first, "starterFilledCorrection": final}
rows = []
for state, header in states.items():
    cards = [exposure.PCard(ch, header if ch == "盲" else fm) for ch, (fm, _) in kc.items()]
    target = next(c for c in cards if c.kanji == "盲")
    starter = [c for c in cards if "starter" in c.tags]
    small = exposure.starter_pool(starter, target)
    holders = [c for c in cards if c.kanji != "盲" and "ぼう" in {k for _, k in c.usable("on")}]
    groups = exposure.pools_of(cards) + [("Starter plus target", small)]
    groups += [("Starter plus target plus " + c.kanji, small + [c])
               for c in holders if c not in small]
    excluded = ro.excluded_keys(target)
    for label, pool in groups:
        result = exposure.reach(target, "on", "もう", pool, excluded)
        seen, hit_seeds = set(), []
        for seed in range(100):
            drawn = ro.question(target, "on", pool, {c.kanji: c for c in pool},
                                random.Random(seed), "もう", excluded)
            assert len(drawn) == len(set(drawn)) == 3
            assert set(drawn) <= result["reachable"]
            seen.update(drawn)
            if "ぼう" in drawn:
                hit_seeds.append(seed)
        rows.append({
            "state": state, "pool": label, "distractors": target.distractors,
            "attestedKey": "ぼう", "drawable": "ぼう" in result["reachable"],
            "curatedDeficits": result["deficits"], "reachable": sorted(result["reachable"]),
            "sampledWrongKeys": sorted(seen), "hitSeeds": hit_seeds,
        })
assert all(r["drawable"] and len(r["hitSeeds"]) == 100
           for r in rows if r["state"] == "initialCapturedTarget" and r["pool"] in {"N1 stack", "All stack"})
assert sum(r["drawable"] for r in rows if r["state"] == "firstCorrection") == 14
assert not any(r["drawable"] or r["hitSeeds"] for r in rows if r["state"] == "starterFilledCorrection")
record = {
    "initialTargetSha256": hashlib.sha256(initial_bytes).hexdigest(),
    "nativeRevision": "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5",
    "inventoryEvidence": "Kanjipedia 盲 explicitly lists outside-table ボウ.",
    "scope": "Three target-metadata states against the same current corpus; the initial target bytes are captured, not a claim that the whole initial corpus was rerun.",
    "retainedApproximation": "reading_options.analyse always counts three fallback keys without subtracting filled curated slots. Its residual ボウ HIT is an overapproximation, unlike reading_exposure.reach and question's native-order sampling.",
    "checks": rows,
    "limits": "Retained, source-bound Python ports, not native execution or arbitrary-pool safety. Exact bounded reachability plus 100 samples for each named pool/state.",
}
(files / "b183-blind-regression.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "checks": len(rows), "sampledDraws": 100 * len(rows),
    "firstCorrectionOneHolderFailures": 14,
    "starterFilledCorrectionFailures": 0,
    "initialTargetSha256": record["initialTargetSha256"],
}))
