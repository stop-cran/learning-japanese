"""Exercise B181's direct kanji exclusions using the inspected native order."""
import copy
import hashlib
import json
import random
from pathlib import Path

import n1lib

root = Path.cwd()
files = Path(__file__).parent
ledger = json.loads((root / "docs/n1-sources/batch-181-progress.json").read_bytes())
current = {ch: meta for ch, (meta, _) in n1lib.load_cards()[0].items()}
pairs = sorted({tuple(sorted((row["kanji"], other)))
                for row in ledger["kanjiQuizAudit"]["directExclusions"] for other in row["exclude"]})
before = copy.deepcopy(current)
for ch in ledger["membership"]:
    before[ch]["quiz_exclusions"] = []


def excluded(pool, a, b):
    return b in pool[a].get("quiz_exclusions", []) or a in pool[b].get("quiz_exclusions", [])


def options(pool, target, seed):
    rng = random.Random(seed)
    chosen, used = [], {pool[target]["title"]}

    def add(c):
        if len(chosen) == 3 or c == target:
            return
        if excluded(pool, target, c) or any(excluded(pool, old, c) for old in chosen):
            return
        if pool[c]["title"] not in used:
            chosen.append(c)
            used.add(pool[c]["title"])

    for c in pool[target].get("distractors", []):
        if c in pool:
            add(c)
    candidates = [c for c in pool if c != target]
    rng.shuffle(candidates)
    candidates.sort(key=lambda c: -sum(tag in pool[target]["tags"] for tag in pool[c]["tags"]))
    for c in candidates:
        add(c)
    return chosen


partial = []
for a, b in pairs:
    assert not excluded(before, a, b) and excluded(current, a, b)
    neutral = []
    for c in sorted(current):
        if c in (a, b) or any(excluded(current, c, other) for other in (a, b, *neutral)):
            continue
        if current[c]["title"] in {current[other]["title"] for other in (a, b, *neutral)}:
            continue
        neutral.append(c)
        if len(neutral) == 2:
            break
    assert len(neutral) == 2
    names = [a, b, *neutral]
    old_pool = {c: before[c] for c in names}
    new_pool = {c: current[c] for c in names}
    for target, forbidden in ((a, b), (b, a)):
        for seed in range(100):
            old = options(old_pool, target, seed)
            new = options(new_pool, target, seed)
            assert forbidden in old and len(old) == 3
            assert forbidden not in new and len(new) == 2
        partial.append({"target": target, "forbidden": forbidden, "pool": names,
                        "beforeDrawable": True, "afterDrawable": False,
                        "afterWrongChoices": 2, "samples": 100})
    for seed in range(100):
        assert {a, b} <= set(options(old_pool, neutral[0], seed))
        chosen = options(new_pool, neutral[0], seed)
        assert not {a, b} <= set(chosen) and len(chosen) == 2
    partial.append({"target": neutral[0], "excludedWrongPair": [a, b], "pool": names,
                    "beforeBothDrawable": True, "afterBothDrawable": False,
                    "afterWrongChoices": 2, "samples": 100})

targets = sorted({c for pair in pairs for c in pair})
full = []
for target in targets:
    observed = set()
    for seed in range(100):
        chosen = options(current, target, seed)
        assert len(chosen) == 3
        assert all(not excluded(current, a, b) for i, a in enumerate([target, *chosen])
                   for b in [target, *chosen][i + 1:])
        observed.update(chosen)
    full.append({"target": target, "samples": 100,
                 "observedWrongOptions": [{"kanji": c, "title": current[c]["title"]} for c in sorted(observed)]})
native = files / "b181-native-QuizBuilder.kt"
record = {
    "batch": 181, "baseCommit": ledger["baseCommit"],
    "nativeRevision": "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5",
    "nativeFile": "core/src/main/kotlin/io/github/stopcran/kanji/core/quiz/QuizBuilder.kt",
    "nativeSha256": hashlib.sha256(native.read_bytes()).hexdigest(),
    "counterfactual": "Current draft with only the ten new kanji's exclusions removed; never a published tree.",
    "pairs": pairs, "partialChecks": partial, "fullPoolChecks": full,
    "limits": "Python port of inspected native selection order, not native execution. Four-card fixtures reproduce each direct pair against the target and between wrong choices. Full-pool draws are samples, not exhaustive random reachability or independent linguistic approval.",
}
(files / "b181-kanji-meaning-proof.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"pairs": len(pairs), "partialChecks": len(partial),
                  "partialDrawsBeforeAndAfter": 200 * len(partial),
                  "fullPoolTargets": len(full), "fullPoolDraws": 100 * len(full)}))
