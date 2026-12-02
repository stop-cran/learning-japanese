"""Reproduce the two initial quiz findings without editing the frozen draft."""
import ast
import copy
import hashlib
import json
import random
import subprocess
from pathlib import Path

import n1lib
import reading_exposure as rexp
import reading_options as ro

files = Path(__file__).parent
snapshot = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
assert snapshot == "bfc689002e636a601ed0483628f7c7509c2de1d5"
cards = {ch: meta for ch, (meta, _) in n1lib.load_cards()[0].items()}
source_path = files / "b181_kanji_meaning_proof.py"
parsed = ast.parse(source_path.read_text("utf-8"))
functions = [node for node in parsed.body
             if isinstance(node, ast.FunctionDef) and node.name in ("excluded", "options")]
assert len(functions) == 2
namespace = {"random": random}
exec(compile(ast.Module(body=functions, type_ignores=[]), str(source_path), "exec"), namespace)
excluded, options = namespace["excluded"], namespace["options"]

proposed = copy.deepcopy(cards)
proposed["爽"]["quiz_exclusions"] += ["昭", "朗"]
meaning = []
for other in ("昭", "朗"):
    names = ["爽", other, "一", "丁"]
    before = {ch: cards[ch] for ch in names}
    after = {ch: proposed[ch] for ch in names}
    assert not excluded(before, "爽", other) and excluded(after, "爽", other)
    for target, forbidden in (("爽", other), (other, "爽")):
        for seed in range(100):
            old, new = options(before, target, seed), options(after, target, seed)
            assert forbidden in old and len(old) == 3
            assert forbidden not in new and len(new) == 2
        meaning.append({
            "target": target, "forbidden": forbidden, "pool": names,
            "beforeDrawable": True, "proposedAfterDrawable": False, "seeds": 100,
        })
    for seed in range(100):
        assert {"爽", other} <= set(options(before, "一", seed))
        assert not {"爽", other} <= set(options(after, "一", seed))
    meaning.append({
        "target": "一", "forbiddenWrongPair": ["爽", other], "pool": names,
        "beforeBothDrawable": True, "proposedAfterBothDrawable": False, "seeds": 100,
    })

pool_cards = [rexp.PCard(ch, meta) for ch, meta in cards.items()]
target = next(c for c in pool_cards if c.kanji == "獲")
assert target.quiz_readings("kun") == ["え.る"]
assert "とる" not in ro.excluded_keys(target)
starter = [c for c in pool_cards if "starter" in c.tags]
pools = rexp.pools_of(pool_cards) + [(rexp.STARTER_LABEL, rexp.starter_pool(starter, target))]
reading = []
for label, pool in pools:
    reach = rexp.reach(target, "kun", "える", pool, ro.excluded_keys(target))
    sampled = []
    for seed in range(1000):
        choices = ro.question(target, "kun", pool, {c.kanji: c for c in pool},
                              random.Random(seed), "える", ro.excluded_keys(target))
        if "とる" in choices:
            sampled.append({"seed": seed, "wrongOptions": choices})
    row = {
        "pool": label, "cards": len(pool), "exactReachable": "とる" in reach["reachable"],
        "holders": sorted(reach["fallback"].get("とる", [])),
        "sampledSeeds": 1000, "observedHits": len(sampled), "firstHit": sampled[:1],
    }
    if label != rexp.STARTER_LABEL:
        assert row["exactReachable"] and sampled
    reading.append(row)

withheld = copy.deepcopy(cards["獲"])
withheld["quizKunyomi"] = []
replacement = rexp.PCard("獲", withheld)
assert replacement.kun == target.kun
assert replacement.quiz_readings("on") == target.quiz_readings("on")
assert replacement.quiz_readings("kun") == []
result = {
    "snapshot": snapshot,
    "meaningFunctionSourceSha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
    "meaningFixtureChecks": meaning,
    "meaningLimits": "Four-card counterfactual fixtures, not a demonstrated shipped depleted pool. The original full-pool curated choices fill the 爽 target.",
    "readingBefore": reading,
    "readingEvidence": "Pinned JMdict 2854609 spells 獲る and reads とる. The existing inventory handles single-kanji headwords, not this okurigana entry; explicit --extra 獲=と.る reproduces the omitted collision.",
    "proposedReadingFix": {
        "quizKunyomi": [], "frozenKunyomiPreserved": withheld["kunyomi"],
        "onPromptsPreserved": replacement.quiz_readings("on"),
        "meaning": "Retain the supported え.る teaching and linked words but withhold this quiz prompt rather than changing frozen metadata or assuming every pool contains three curated shields.",
    },
    "limits": "Unmodified signed draft plus explicitly named proposed counterfactuals. Python ports, not Kotlin/native execution. Proposed repairs are not yet applied or independently accepted.",
}
out = files / "b181-review-reproductions.json"
assert not out.exists()
out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"snapshot": snapshot, "meaningFixtures": len(meaning),
                  "readingBefore": reading}, ensure_ascii=False))
