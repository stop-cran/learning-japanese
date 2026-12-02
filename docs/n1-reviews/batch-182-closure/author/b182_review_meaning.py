"""Compare the reported word pairs against the actual initial candidate corpus."""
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
stage = sys.argv[1]
assert stage in ("initial", "corrected")
initial = json.loads((files / "b182-panel-state.json").read_bytes())["snapshot"]
pairs = [("瑠璃", "紺"), ("疫病", "天然痘"), ("音痴", "稚拙")]
source = root / "docs/n1-reviews/batch-156-closure/packet/evidence/audits/word_quiz_audit.py"
code = source.read_text("utf-8").split('print("# Word-quiz option audit")')[0]
namespace = {"__name__": "bounded_word_port", "__file__": str(source)}
sys.argv = [str(source), str(root), *(a for a, _ in pairs)]
exec(compile(code, str(source), "exec"), namespace)
current = namespace["W"]
before = copy.deepcopy(current)


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args])


changed = git("diff", "--name-only", initial, "--", "words").decode().splitlines()
for name in changed:
    old = yaml.safe_load(git("show", initial + ":" + name).decode("utf-8").split("---", 2)[1])
    now = yaml.safe_load((root / name).read_text("utf-8").split("---", 2)[1])
    word = old["word"]
    before[word]["title"] = old["title"]
    before[word]["excl"] = old.get("quiz_exclusions", [])
    for key in ("title", "quiz_exclusions"):
        if key in old:
            now[key] = old[key]
        else:
            now.pop(key, None)
    assert old == now, name
manifest_bytes = (root / "manifest.json").read_bytes()
manifest = json.loads(manifest_bytes)
word_paths = {name: digest for name, digest in manifest["files"].items()
              if name.startswith("words/") and name.endswith(".md")}
assert {Path(name).stem for name in word_paths} == set(current)
for name, digest in word_paths.items():
    assert hashlib.sha256((root / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest() == digest, name
helpers = (files / "b173_meaning_regressions.py").read_text("utf-8")
helpers = helpers[helpers.index("def summary("):helpers.index("\nrows = []")]
helpers = helpers.replace("def sampled(pool, target, seed):",
                          "def sampled(pool, target, seed, expected_count=3):")
helpers = helpers.replace("assert len(chosen) == 3", "assert len(chosen) == expected_count")
exec(compile(helpers, str(files / "b182-review-meaning-helpers.py"), "exec"))

rows, partial = [], []
for a, b in pairs:
    guard = a != "音痴"
    assert not namespace["excluded"](before[a], before[b])
    for target, partner in ((a, b), (b, a)):
        old_tier, new_tier = summary(before, target), summary(current, target)
        old_hits, new_hits, old_drawn, new_drawn = 0, 0, set(), set()
        for seed in range(100):
            old_draw, new_draw = sampled(before, target, seed), sampled(current, target, seed)
            old_hits += partner in old_draw
            new_hits += partner in new_draw
            old_drawn.update(old_draw)
            new_drawn.update(new_draw)
        assert old_hits > 0, (target, partner, "Not reproduced")
        if stage == "corrected" and guard:
            assert namespace["excluded"](current[target], current[partner])
            assert partner not in new_tier and new_hits == 0
        if stage == "corrected" and not guard:
            assert before["音痴"]["title"] == "tone-deafness; ineptness in a field"
            assert current["音痴"]["title"] == "tone-deafness"
        label = lambda word: {"word": word, "title": current[word]["title"]}
        rows.append({
            "target": target, "partner": partner,
            "remedy": "direct pair exclusion" if guard else "primary musical label; suffix remains qualified in prose",
            "initialTargetTitle": before[target]["title"],
            "initialPartnerTitle": before[partner]["title"],
            "currentTargetTitle": current[target]["title"],
            "currentPartnerTitle": current[partner]["title"],
            "initialPrintedTierContainedPair": partner in old_tier,
            "currentPrintedTierContainsPair": partner in new_tier,
            "initialPairDraws": old_hits, "currentPairDraws": new_hits, "seedsPerState": 100,
            "excludedNow": namespace["excluded"](current[target], current[partner]),
            "newAtPrintedCutoff": [label(w) for w in sorted(new_tier - old_tier)],
            "newSampledLabels": [label(w) for w in sorted(new_drawn - old_drawn)],
            "sampledOutsidePrintedTier": [label(w) for w in sorted(new_drawn - new_tier)],
            "currentModeledTier": [label(w) for w in sorted(new_tier)],
        })
        if guard and stage == "corrected":
            names = {target, partner, "カメラ", "ホテル"}
            old_pool, new_pool = ({w: pool[w] for w in names} for pool in (before, current))
            for seed in range(100):
                assert partner in sampled(old_pool, target, seed)
                assert partner not in sampled(new_pool, target, seed, expected_count=2)
            partial.append({
                "target": target, "partner": partner, "pool": sorted(names),
                "beforeDrawable": True, "afterDrawable": False,
                "afterWrongChoices": 2, "excludedChoiceNotRestoredToFillSlots": True,
            })
head = git("rev-parse", "HEAD").decode().strip()
dirty = bool(git("status", "--porcelain").strip())
if stage == "initial":
    assert head == initial and not dirty and not changed
out = files / ("b182-review-meaning-" + stage + ".json")
assert not out.exists()
out.write_text(json.dumps({
    "initialSnapshot": initial, "candidateCommit": None if dirty else head,
    "candidateTreeState": "working tree" if dirty else "clean committed tree",
    "candidateManifestSha256": hashlib.sha256(manifest_bytes).hexdigest(),
    "candidateContentVersion": manifest["contentVersion"], "verifiedWordCorpusFiles": len(word_paths),
    "pairs": pairs, "targets": rows, "partialPoolChecks": partial,
    "sampledFullPoolDrawsBeforeAndAfter": 1200,
    "sampledPartialPoolDrawsBeforeAndAfter": len(partial) * 200,
    "limits": "Actual initial title/exclusion metadata, not an all-exclusions-removed counterfactual. Native-order Python sampling and conservative cutoff tiers, not native execution or exhaustive future-pool proof. Retained choices after a title restriction still need semantic review; a category/example guard is not a synonym claim.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "stage": stage, "directions": len(rows),
    "pairDraws": [{"target": r["target"], "partner": r["partner"],
                  "before": r["initialPairDraws"], "after": r["currentPairDraws"]}
                 for r in rows],
    "partialCases": len(partial), "wordCorpusFiles": len(word_paths),
}, ensure_ascii=False))
