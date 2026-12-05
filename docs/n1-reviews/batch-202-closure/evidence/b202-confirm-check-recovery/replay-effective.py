"""Check the five corrected direct pairs and bounded fallback effects."""
import copy
import hashlib
import itertools
import json
import random
import subprocess
import sys
from pathlib import Path
import yaml

root = Path.cwd()
files = Path(__file__).parent
initial = "Counterfactual current tree with only the five new words' direct exclusions removed; never a published snapshot."
ledger = _initial_ledger
new = {r["article"][6:-3] for r in ledger["supportMappings"] if r["newArticle"]}
pairs = sorted({tuple(sorted((row["word"], other))) for row in ledger["wordQuizAudit"]["directExclusions"] for other in row["exclude"]})
source = root / "docs/n1-reviews/batch-156-closure/packet/evidence/audits/word_quiz_audit.py"
code = source.read_text("utf-8").split('print("# Word-quiz option audit")')[0]
namespace = {"__name__": "bounded_word_port", "__file__": str(source)}
sys.argv = [str(source), str(root), *(a for a, _ in pairs)]
exec(compile(code, str(source), "exec"), namespace)
current = namespace["W"]
for recovered_word, old_exclusions in _recovered_exclusions.items():
    current[recovered_word]["excl"] = old_exclusions[:]
before = copy.deepcopy(current)
for word in new:
    before[word]["excl"] = []


def summary(pool, target):
    eligible = [w for w in pool[target]["cur"] if w in pool and w != target
                and not namespace["excluded"](pool[target], pool[w])]
    reached = set()
    for selection in itertools.permutations(eligible, min(2, len(eligible))):
        trial = dict(pool)
        trial[target] = {**pool[target], "cur": list(selection)}
        namespace["W"] = trial
        cur, over, missing, need, threshold, candidates = namespace["meaning"](trial[target])
        assert not over and not missing and threshold is not None, target
        reached.update(c["word"] for c in cur)
        reached.update(c["word"] for score, c in candidates if score >= threshold)
    return reached


def sampled(pool, target, seed, expected_count=3):
    rng = random.Random(seed)
    target = pool[target]
    chosen, used_words, used_titles = [], {target["word"]}, {target["title"]}
    def add(candidate):
        if len(chosen) == 3 or candidate["word"] in used_words or candidate["title"] in used_titles:
            return
        if namespace["excluded"](target, candidate) or any(namespace["excluded"](x, candidate) for x in chosen):
            return
        used_words.add(candidate["word"])
        used_titles.add(candidate["title"])
        chosen.append(candidate)
    curated = list(target["cur"])
    rng.shuffle(curated)
    curated = [pool[w] for w in curated if w in pool and w != target["word"] and not namespace["excluded"](target, pool[w])]
    for candidate in curated[:2]:
        add(candidate)
    candidates = [c for c in pool.values() if c["word"] != target["word"]]
    rng.shuffle(candidates)
    candidates.sort(key=lambda c: -namespace["score"](target, c))
    for candidate in candidates:
        add(candidate)
    assert len(chosen) == expected_count
    return {c["word"] for c in chosen}


rows = []
for a, b in pairs:
    assert not namespace["excluded"](before[a], before[b])
    assert namespace["excluded"](current[a], current[b]) and namespace["excluded"](current[b], current[a])
    for target, forbidden in ((a, b), (b, a)):
        old_tier, new_tier = summary(before, target), summary(current, target)
        assert forbidden not in new_tier
        old_sample, new_sample = set(), set()
        for seed in range(100):
            old_sample.update(sampled(before, target, seed))
            draw = sampled(current, target, seed)
            assert forbidden not in draw
            new_sample.update(draw)
        label = lambda word: {"word": word, "title": current[word]["title"]}
        rows.append({
            "target": target, "forbidden": forbidden, "symmetricExclusionConfirmed": True,
            "initialTierContainedPair": forbidden in old_tier,
            "currentModeledTier": [label(w) for w in sorted(new_tier)],
            "newAtPrintedCutoff": [label(w) for w in sorted(new_tier - old_tier)],
            "newSampledLabels": [label(w) for w in sorted(new_sample - old_sample)],
            "sampledOutsidePrintedTier": [label(w) for w in sorted(new_sample - new_tier)],
        })

partial = []
for a, b in pairs:
    for target, forbidden in ((a, b), (b, a)):
        names = {target, forbidden, "カメラ", "ホテル"}
        old_pool = {w: before[w] for w in names}
        new_pool = {w: current[w] for w in names}
        same_label = old_pool[target]["title"] == old_pool[forbidden]["title"]
        if not same_label:
            assert forbidden in summary(old_pool, target)
        assert namespace["excluded"](new_pool[target], new_pool[forbidden])
        for seed in range(100):
            old_draw = sampled(old_pool, target, seed, expected_count=2 if same_label else 3)
            assert (forbidden in old_draw) == (not same_label)
            assert forbidden not in sampled(new_pool, target, seed, expected_count=2)
        partial.append({"target": target, "forbidden": forbidden,
                        "pool": sorted(names), "beforeDrawable": not same_label,
                        "beforeBlockedByIdenticalTitle": same_label,
                        "beforeWrongChoices": 2 if same_label else 3,
                        "afterDrawable": False, "afterWrongChoices": 2,
                        "excludedChoiceNotRestoredToFillSlots": True})
assert {tuple(sorted((row["target"], row["forbidden"]))) for row in partial
        if row["beforeBlockedByIdenticalTitle"]} == {pair for pair in pairs if before[pair[0]]["title"] == before[pair[1]]["title"]}

native = files / "b172-native-Words.kt"
assert hashlib.sha256(native.read_bytes()).hexdigest() == "bc809b348125c56d88ee454965ac316c76d2091e35cd25631d082569fb36c311"
record = {
    "initialSnapshot": initial, "correctedTree": "B202 author draft; snapshot bound by review packet",
    "pairs": pairs, "targets": rows, "partialPoolChecks": partial, "sampledBeforeAndAfterDraws": 400 * len(pairs),
    "nativeRevision": "7b547e97af1ed611681a2ae58f92f34ddc352f8e",
    "nativeSourceSha256": hashlib.sha256(native.read_bytes()).hexdigest(),
    "limits": "Direct exclusions are symmetric in the inspected native select function. Cutoff tiers use the retained approximation; native-order Python samples additionally check wrong-option-to-wrong-option exclusions and distinct titles. Sampling is not exhaustive reachability or native execution, and labels require semantic review."
}
(files / "b202-confirm-check-recovery" / "reproduced-initial.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"pairs": len(pairs), "directionalPartialChecks": len(partial),
                  "sampledFullPoolDraws": 400 * len(pairs), "sampledBeforeAndAfterPartialPoolDraws": 400 * len(pairs),
                  "output": str(files / "b202-confirm-check-recovery" / "reproduced-initial.json")}))



record_path = files / "b202-confirm-check-recovery" / "reproduced-initial.json"
record = json.loads(record_path.read_bytes())
record["nativeRevision"] = "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5"
record["nativeSourceSha256"] = hashlib.sha256((files / "b192-native-Words.kt").read_bytes()).hexdigest()
record_path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")

