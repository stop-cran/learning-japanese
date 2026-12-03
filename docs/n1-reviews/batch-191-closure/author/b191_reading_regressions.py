"""Reject a documented 襟 reading as a wrong option in the observed padded pools."""
from pathlib import Path
import hashlib
import json
import random
import sys

import n1lib
import reading_exposure as exposure
import reading_options as ro

root = Path.cwd()
files = Path(__file__).parent
label = sys.argv[1]
assert label.replace("-", "").isalnum()
destination = files / f"b191-reading-regressions-{label}.json"
assert not destination.exists()
metadata = n1lib.load_cards()[0]
cards = [exposure.PCard(c, fm) for c, (fm, _) in metadata.items()]
by_id = {card.kanji: card for card in cards}
target = by_id["襟"]
starter = [card for card in cards if "starter" in card.tags]
excluded = ro.excluded_keys(target)
rows = []
for holder in ("棟", "胸"):
    pool = exposure.starter_pool(starter, target) + [by_id[holder]]
    reachable = exposure.reach(target, "kun", "えり", pool, excluded)["reachable"]
    hits = 0
    for seed in range(400):
        wrong = ro.question(target, "kun", pool, {c.kanji: c for c in pool},
                            random.Random(seed), "えり", excluded)
        assert len(wrong) == len(set(wrong)) == 3
        hits += "むね" in wrong
    rows.append({"target": "襟", "prompt": "えり", "holder": holder,
                 "validAlternative": "むね", "reachable": "むね" in reachable,
                 "hits": hits, "draws": 400, "poolCards": len(pool),
                 "curatedChoices": target.distractors})
record = {
    "label": label, "targetRawSha256": hashlib.sha256((root / "kanji" / "襟.md").read_bytes()).hexdigest(),
    "cases": rows,
    "source": "Inspected Kanjipedia 襟 character entry, outside-table むね.",
    "limits": "Retained Python port with actual current cards and Starter-plus-one-holder pools. Not native execution or arbitrary-pool certification.",
}
destination.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(record, ensure_ascii=False))
assert not any(row["reachable"] or row["hits"] for row in rows), "A documented 襟 reading is offered as wrong"
