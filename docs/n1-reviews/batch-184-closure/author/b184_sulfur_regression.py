"""Reproduce the captured 硫 failure and test the corrected target in named pools."""
import hashlib
import json
import random
from pathlib import Path

import n1lib
import reading_exposure as exposure
import reading_options as ro

files = Path(__file__).parent
kc, _ = n1lib.load_cards()
initial_bytes = (files / "b184-before-author-corrections" / "runtime" / "kanji" / "硫.md").read_bytes()
initial = n1lib.parse(initial_bytes.decode("utf-8").replace("\r\n", "\n"))[0]
final = kc["硫"][0]
assert initial["distractors"] == ["流", "硝", "砕"]
assert final["distractors"] == ["研", "破", "硝"]
rows = []
for state, header in {"capturedInitialTarget": initial, "correctedTarget": final}.items():
    cards = [exposure.PCard(ch, header if ch == "硫" else fm) for ch, (fm, _) in kc.items()]
    target = next(card for card in cards if card.kanji == "硫")
    starter = [card for card in cards if "starter" in card.tags]
    small = exposure.starter_pool(starter, target)
    holders = [card for card in cards if card.kanji != "硫"
               and "る" in {key for _, key in card.usable("on")}]
    groups = exposure.pools_of(cards) + [("Starter plus target", small)]
    groups += [("Starter plus target plus " + card.kanji, small + [card])
               for card in holders if card not in small]
    excluded = ro.excluded_keys(target)
    for label, pool in groups:
        result = exposure.reach(target, "on", "りゅう", pool, excluded)
        seen, hit_seeds = set(), []
        for seed in range(100):
            drawn = ro.question(target, "on", pool, {card.kanji: card for card in pool},
                                random.Random(seed), "りゅう", excluded)
            assert len(drawn) == len(set(drawn)) == 3
            assert set(drawn) <= result["reachable"]
            seen.update(drawn)
            if "る" in drawn:
                hit_seeds.append(seed)
        rows.append({
            "state": state, "pool": label, "distractors": target.distractors,
            "attestedKey": "る", "drawable": "る" in result["reachable"],
            "curatedDeficits": result["deficits"], "reachable": sorted(result["reachable"]),
            "sampledWrongKeys": sorted(seen), "hitSeeds": hit_seeds,
        })
assert all(row["drawable"] and row["hitSeeds"] for row in rows
           if row["state"] == "capturedInitialTarget" and row["pool"] in {"N1 stack", "All stack"})
assert not any(row["drawable"] or row["hitSeeds"] for row in rows if row["state"] == "correctedTarget")
record = {
    "initialTargetSha256": hashlib.sha256(initial_bytes).hexdigest(),
    "nativeRevision": "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5",
    "inventoryEvidence": "Kanjipedia's 硫 character entry explicitly lists the additional on reading ル.",
    "scope": "Two target-metadata states against the same current corpus; the initial target bytes are captured. This is not a claim that the complete original corpus was rerun.",
    "checks": rows,
    "limits": "Retained source-bound Python ports, not native execution or arbitrary-pool safety. Exact bounded reachability and 100 samples for every named pool/state; full, Starter and single-holder extension pools only.",
}
(files / "b184-sulfur-regression.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"checks": len(rows), "sampledDraws": 100 * len(rows),
                  "correctedFailures": 0, "initialTargetSha256": record["initialTargetSha256"]}))
