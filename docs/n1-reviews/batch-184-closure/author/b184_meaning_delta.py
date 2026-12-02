"""Reproduce the six corrected pairs against the actual signed initial candidate."""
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
initial = json.loads((files / "b184-panel-state.json").read_bytes())["snapshot"]
ledger = json.loads((root / "docs/n1-sources/batch-184-progress.json").read_bytes())
pairs = ledger["sources"]["reviewCorrections"]["meaningPairs"]
assert len(pairs) == 6
source = root / "docs/n1-reviews/batch-156-closure/packet/evidence/audits/word_quiz_audit.py"
code = source.read_text("utf-8").split('print("# Word-quiz option audit")')[0]
namespace = {"__name__": "bounded_word_port", "__file__": str(source)}
sys.argv = [str(source), str(root), *(a for a, _ in pairs)]
exec(compile(code, str(source), "exec"), namespace)
current = namespace["W"]
before = copy.deepcopy(current)
for word in {a for a, _ in pairs}:
    blob = subprocess.check_output(["git", "show", f"{initial}:words/{word}.md"])
    fm = yaml.safe_load(blob.decode("utf-8").split("---", 2)[1])
    assert fm["title"] == current[word]["title"] and fm["reading"] == current[word]["reading"]
    before[word]["excl"] = fm.get("quiz_exclusions", [])
retained = (files / "b173_meaning_regressions.py").read_text("utf-8")
functions = retained[retained.index("def summary("):retained.index("\nrows = []")]
functions = functions.replace("def sampled(pool, target, seed):",
                              "def sampled(pool, target, seed, expected_count=3):")
functions = functions.replace("assert len(chosen) == 3", "assert len(chosen) == expected_count")
exec(compile(functions, str(files / "b184-delta-retained-functions.py"), "exec"))
rows = []
for a, b in pairs:
    assert not namespace["excluded"](before[a], before[b])
    assert namespace["excluded"](current[a], current[b])
    for target, forbidden in ((a, b), (b, a)):
        names = {target, forbidden, "カメラ", "ホテル"}
        old_pool = {w: before[w] for w in names}
        new_pool = {w: current[w] for w in names}
        old_count = new_count = 0
        old_partial = new_partial = 0
        for seed in range(100):
            old_count += forbidden in sampled(before, target, seed)
            new_count += forbidden in sampled(current, target, seed)
            old_partial += forbidden in sampled(old_pool, target, seed)
            new_partial += forbidden in sampled(new_pool, target, seed, expected_count=2)
        assert new_count == new_partial == 0
        assert old_partial == 100
        rows.append({
            "target": target, "title": current[target]["title"],
            "forbidden": forbidden, "forbiddenTitle": current[forbidden]["title"],
            "initialFullPoolHits": old_count, "correctedFullPoolHits": new_count,
            "partialPool": sorted(names), "initialPartialPoolHits": old_partial,
            "correctedPartialPoolHits": new_partial,
            "remainingWrongChoices": 2, "excludedChoiceNeverRestored": True,
        })
result = {
    "initialSnapshot": initial, "correctedTree": "Uncommitted B184 review corrections; bind to the later confirmation snapshot.",
    "pairs": pairs, "checks": rows, "fullPoolDraws": 2400, "partialPoolDraws": 2400,
    "nativeSourceSha256": hashlib.sha256((files / "b184-native-Words.kt").read_bytes()).hexdigest(),
    "limits": "Actual initial headers, not an all-exclusions-removed counterfactual. Native-order Python sampling and named partial fixtures, not native execution or universal future-pool safety.",
}
(files / "b184-meaning-delta.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(result, ensure_ascii=False, indent=2))
