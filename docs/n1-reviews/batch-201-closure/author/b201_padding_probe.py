"""Reproduce the observed 麻/汚 padding collision before changing any card."""
import json
from pathlib import Path

import n1lib
import reading_exposure as exposure
import reading_options as ro

F = Path(__file__).parent
kc, _ = n1lib.load_cards()
pool = [exposure.PCard(c, fm) for c, (fm, _) in kc.items()]
by_id = {c.kanji: c for c in pool}
starter = [c for c in pool if "starter" in c.tags]
target = by_id["麻"]
small = exposure.starter_pool(starter, target) + [by_id["汚"]]
before = exposure.reach(target, "on", ro.key("マ"), small, ro.excluded_keys(target))
assert "お" in before["reachable"], before
record = {"before": {
    "distractors": target.distractors, "pool": [c.kanji for c in small],
    "curatedCards": before["curated_cards"], "reachable": sorted(before["reachable"]),
    "witness": "お", "holder": "汚", "scope": "Starter plus 麻 and one already-started 汚 holder.",
}, "probes": []}
for choices in (["床", "磨", "木"], ["床", "木", "度"], ["床", "木", "広"]):
    fm = {**kc["麻"][0], "distractors": choices}
    changed = exposure.PCard("麻", fm)
    test_pool = [changed if c.kanji == "麻" else c for c in small]
    after = exposure.reach(changed, "on", ro.key("マ"), test_pool, ro.excluded_keys(changed))
    record["probes"].append({
        "distractors": choices, "curatedCards": after["curated_cards"],
        "stillDrawable": "お" in after["reachable"], "reachable": sorted(after["reachable"]),
    })
out = F / "b201-padding-probe.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(record, ensure_ascii=False))
