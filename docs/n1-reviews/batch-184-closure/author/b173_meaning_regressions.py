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
initial = json.loads((files / "b173-panel-state.json").read_bytes())["snapshot"]
pairs = [("搭乗", "乗車"), ("搬送", "配達"), ("携帯", "電話"), ("控える", "こらえる"), ("控え", "代わり")]
source = root / "docs/n1-reviews/batch-156-closure/packet/evidence/audits/word_quiz_audit.py"
code = source.read_text("utf-8").split('print("# Word-quiz option audit")')[0]
namespace = {"__name__": "bounded_word_port", "__file__": str(source)}
sys.argv = [str(source), str(root), *(a for a, _ in pairs)]
exec(compile(code, str(source), "exec"), namespace)
current = namespace["W"]
before = copy.deepcopy(current)
for a, _ in pairs:
    text = subprocess.check_output(["git", "show", f"{initial}:words/{a}.md"]).decode("utf-8")
    fm = yaml.safe_load(text.split("---", 2)[1])
    assert fm["title"] == current[a]["title"] and fm["reading"] == current[a]["reading"]
    before[a]["excl"] = fm.get("quiz_exclusions", [])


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


def sampled(pool, target, seed):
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
    assert len(chosen) == 3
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
native = files / "b172-native-Words.kt"
assert hashlib.sha256(native.read_bytes()).hexdigest() == "bc809b348125c56d88ee454965ac316c76d2091e35cd25631d082569fb36c311"
record = {
    "initialSnapshot": initial, "correctedTree": "uncommitted review corrections; snapshot bound by confirmation packet",
    "pairs": pairs, "targets": rows, "sampledBeforeAndAfterDraws": 2000,
    "nativeRevision": "7b547e97af1ed611681a2ae58f92f34ddc352f8e",
    "nativeSourceSha256": hashlib.sha256(native.read_bytes()).hexdigest(),
    "limits": "Direct exclusions are symmetric in the inspected native select function. Cutoff tiers use the retained approximation; native-order Python samples additionally check wrong-option-to-wrong-option exclusions and distinct titles. Sampling is not exhaustive reachability or native execution, and labels require semantic review."
}
(files / "b173-meaning-regressions.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps([{"target": r["target"], "newAtCutoff": r["newAtPrintedCutoff"],
                   "newSampled": r["newSampledLabels"], "outsideCutoff": r["sampledOutsidePrintedTier"]} for r in rows], ensure_ascii=False))
