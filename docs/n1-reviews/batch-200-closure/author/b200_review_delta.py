"""Measure the one-header review delta without replacing the initial proof."""
import ast
import copy
import hashlib
import itertools
import json
import random
import re
import subprocess
from pathlib import Path
from types import SimpleNamespace

F = Path(__file__).parent
ROOT = Path.cwd()
INITIAL = "98790369cb1f6a32d6b6d3f6b303dcd237744721"
OUT = F / "b200-review-selector-delta.json"
assert not OUT.exists(), OUT


def load_functions(path, names, namespace, source=None):
    source = path.read_text("utf-8") if source is None else source
    nodes = [node for node in ast.parse(source).body
             if isinstance(node, ast.FunctionDef) and node.name in names]
    assert {node.name for node in nodes} == set(names)
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(path), "exec"), namespace)


audit = ROOT / "docs/n1-reviews/batch-156-closure/packet/evidence/audits/word_quiz_audit.py"
namespace = {"re": re, "FM": re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)}
load_functions(audit, {"front", "excluded", "score", "meaning"}, namespace)
front = namespace["front"]
current = {}
for path in sorted((ROOT / "words").glob("*.md")):
    row = front(path)
    current[row["word"]] = {
        "word": row["word"], "reading": row.get("reading", ""),
        "title": row["title"], "type": row.get("type") or None,
        "kanji": row.get("kanji", []), "tags": row.get("tags", []),
        "excl": row.get("quiz_exclusions", []), "cur": row.get("quiz_distractors", []),
    }
before = copy.deepcopy(current)
initial_card = F / "b200-packet-98790369cb1f/words-駆使.md"
initial_blob = subprocess.check_output(["git", "show", INITIAL + ":words/駆使.md"])
assert initial_card.read_bytes() == "FILE words/駆使.md\n".encode("utf-8") + initial_blob
initial_file = SimpleNamespace(read_text=lambda encoding: initial_blob.decode(encoding))
before["駆使"]["excl"] = front(initial_file)["quiz_exclusions"]
assert current["駆使"]["excl"] == before["駆使"]["excl"] + ["激励"]
assert not namespace["excluded"](before["駆使"], before["激励"])
assert namespace["excluded"](current["駆使"], current["激励"])

sample_source = F / "b173_meaning_regressions.py"
sample_text = sample_source.read_text("utf-8")
assert sample_text.count("def sampled(pool, target, seed):") == 1
assert sample_text.count("assert len(chosen) == 3") == 1
sample_text = sample_text.replace(
    "def sampled(pool, target, seed):",
    "def sampled(pool, target, seed, expected_count=3):",
).replace("assert len(chosen) == 3", "assert len(chosen) == expected_count")
sample_ns = {"random": random, "itertools": itertools, "namespace": namespace}
load_functions(sample_source, {"summary", "sampled"}, sample_ns, sample_text)
summary, sampled = sample_ns["summary"], sample_ns["sampled"]

initial_proof_path = F / "b200-before-review-fixes-98790369cb1f/b200-meaning-regressions.json"
initial_proof = json.loads(initial_proof_path.read_bytes())
original_tiers = {}
for row in initial_proof["targets"]:
    tier = {item["word"] for item in row["currentModeledTier"]}
    assert row["target"] not in original_tiers or original_tiers[row["target"]] == tier
    original_tiers[row["target"]] = tier
ledger = json.loads((ROOT / "docs/n1-sources/batch-200-progress.json").read_bytes())
new_words = sorted({Path(row["article"]).stem for row in ledger["supportMappings"]
                    if row["newArticle"]})
assert len(new_words) == 16 and len(current) == 5778
targets = sorted(set(new_words) | {"激励"})
label = lambda key: {"word": key, "reading": current[key]["reading"],
                     "title": current[key]["title"]}
rows = []
for target in targets:
    old_tier, new_tier = summary(before, target), summary(current, target)
    assert old_tier == original_tiers[target], target
    old_seen, new_seen = set(), set()
    before_hits, after_hits = [], []
    for seed in range(100):
        old_draw, new_draw = sampled(before, target, seed), sampled(current, target, seed)
        old_seen.update(old_draw)
        new_seen.update(new_draw)
        if {"駆使", "激励"} <= {target, *old_draw}:
            before_hits.append(seed)
        if {"駆使", "激励"} <= {target, *new_draw}:
            after_hits.append(seed)
    assert not after_hits, target
    rows.append({
        "target": target, "newWord": target in new_words,
        "beforeModeledTier": [label(key) for key in sorted(old_tier)],
        "currentModeledTier": [label(key) for key in sorted(new_tier)],
        "addedAtCutoff": [label(key) for key in sorted(new_tier - old_tier)],
        "removedAtCutoff": [label(key) for key in sorted(old_tier - new_tier)],
        "newSampledSinceInitial": [label(key) for key in sorted(new_seen - old_seen)],
        "sampledOutsidePrintedTier": [label(key) for key in sorted(new_seen - new_tier)],
        "beforePairCoPresenceSeeds": before_hits, "afterPairCoPresenceSeeds": after_hits,
    })
    print(json.dumps({"target": target, "tier": len(new_tier),
                      "addedAtCutoff": sorted(new_tier - old_tier),
                      "newSampled": sorted(new_seen - old_seen),
                      "outsideTier": sorted(new_seen - new_tier)}, ensure_ascii=False), flush=True)

partial = []
for target in ("駆使", "激励", "カメラ"):
    old_pool = {key: before[key] for key in ("駆使", "激励", "カメラ", "ホテル")}
    new_pool = {key: current[key] for key in old_pool}
    old_draws = [sampled(old_pool, target, seed) for seed in range(32)]
    new_draws = [sampled(new_pool, target, seed, 2) for seed in range(32)]
    old_hits = sum({"駆使", "激励"} <= {target, *draw} for draw in old_draws)
    new_hits = sum({"駆使", "激励"} <= {target, *draw} for draw in new_draws)
    assert old_hits == 32 and new_hits == 0
    partial.append({"target": target, "seeds": 32, "beforePairCoPresence": old_hits,
                    "afterPairCoPresence": new_hits, "afterChoiceCount": 3,
                    "afterDraws": [sorted(draw) for draw in new_draws]})

manifest = json.loads((ROOT / "manifest.json").read_bytes())
expected_changes = {"kanji/餓.md", "words/駆使.md", "words/飢餓.md",
                    "words/頻繁.md", "docs/n1-sources/batch-200-progress.json", "manifest.json"}
changes = set(subprocess.check_output(
    ["git", "-c", "core.quotepath=false", "diff", "--name-only", INITIAL]
).decode("utf-8").splitlines())
assert changes == expected_changes, changes
record = {
    "initialSnapshot": INITIAL,
    "gitHead": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "contentVersion": manifest["contentVersion"],
    "sourceProofSha256": hashlib.sha256(initial_proof_path.read_bytes()).hexdigest(),
    "changedRawSha256": {
        name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
        for name in sorted(changes)
    },
    "selectorSources": {
        str(path.name): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in (audit, sample_source, F / "b200-native-source-binding.json")
    },
    "wordHeaderChanges": {"駆使": {"addedExclusions": ["激励"]}},
    "targets": rows, "partial": partial,
    "fullBeforeAndAfterDraws": len(targets) * 200,
    "partialBeforeAndAfterDraws": 192,
    "limits": [
        "Retained Python port, separately bound to the current native-source equality record; not JVM or device execution.",
        "Cutoff sets are approximations; sampled outside-tier labels are retained, and sampling is not universal safety.",
        "The initial comparison is the signed B200 candidate, not the public baseline or a no-exclusion counterfactual.",
        "The four-card count override only permits the expected three total choices after exclusion; no unsafe refill.",
        "Exact article and source bytes, not gitHead alone, identify this uncommitted corrected tree.",
    ],
}
OUT.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"output": OUT.name, "fullDraws": len(targets) * 200,
                  "partialDraws": 192, "postFixPairHits": 0}))
