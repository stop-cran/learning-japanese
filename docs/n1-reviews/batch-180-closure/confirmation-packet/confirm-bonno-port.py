"""Bound Bonno's full-pool options using the inspected default native selection."""
import ast
import hashlib
import json
import random
import re
import subprocess
import sys
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
assert head == "99e6afab4651cd1398513557e6a81125a1a9c158"
assert not subprocess.check_output(["git", "-c", "core.longpaths=true", "status", "--porcelain"]).strip()
source = root / "docs" / "n1-reviews" / "batch-156-closure" / "packet" / "evidence" / "audits" / "word_quiz_audit.py"
code = source.read_text("utf-8").split('print("# Word-quiz option audit")')[0]
namespace = {"__name__": "bonno_word_port", "__file__": str(source)}
sys.argv = [str(source), str(root), "煩悩"]
exec(compile(code, str(source), "exec"), namespace)
pool = namespace["W"]
target = pool["煩悩"]
curated, over, missing, need, threshold, candidates = namespace["meaning"](target)
assert not curated and not over and not missing and need == 3
tier = [row for score, row in candidates if score == threshold]
assert all(score <= threshold for score, _ in candidates)
inventory_dir = files / "b180-bonno-inventory"
inventory = json.loads((inventory_dir / "inventory.json").read_bytes())
labels = {}
for part in inventory["parts"]:
    payload = (inventory_dir / part["name"]).read_bytes()
    assert hashlib.sha256(payload).hexdigest() == part["sha256"]
    for line in payload.decode().splitlines()[2:]:
        match = re.fullmatch(r"(\S+) \((.*?)\) \[(\d+)\]: (.*)", line)
        assert match, line
        word, reading, score, title = match.groups()
        assert word not in labels
        labels[word] = (reading, int(score), title)
assert labels == {row["word"]: (row["reading"], threshold, row["title"]) for row in tier}
blocked = {}
for chosen in tier:
    blocked[chosen["word"]] = sum(
        candidate["title"] == chosen["title"] or namespace["excluded"](chosen, candidate)
        for candidate in tier)
maximum = max(blocked.values())
lower_bound = len(tier) - 2 * maximum
assert lower_bound > 0
tree = ast.parse((files / "b173_meaning_regressions.py").read_text("utf-8"))
function = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "sampled"]
assert len(function) == 1
exec(compile(ast.Module(body=function, type_ignores=[]), "existing-native-order-sampler", "exec"))
sampled_labels = set()
for seed in range(1000):
    draw = sampled(pool, "煩悩", seed)
    assert len(draw) == 3 and draw <= labels.keys()
    sampled_labels.update(draw)
native = files / "b172-native-Words.kt"
native_hash = hashlib.sha256(native.read_bytes()).hexdigest()
assert native_hash == "bc809b348125c56d88ee454965ac316c76d2091e35cd25631d082569fb36c311"
record = {
    "snapshot": head,
    "target": "煩悩",
    "title": target["title"],
    "nativeRevision": "7b547e97af1ed611681a2ae58f92f34ddc352f8e",
    "nativeSourceSha256": native_hash,
    "wordPool": len(pool),
    "curatedChoices": 0,
    "topScore": threshold,
    "topTierLabels": len(tier),
    "inventorySha256": hashlib.sha256((inventory_dir / "inventory.json").read_bytes()).hexdigest(),
    "maximumTierLabelsBlockedByOneChoice": maximum,
    "maximumBlockers": sorted(word for word, count in blocked.items() if count == maximum),
    "remainingTierLabelsLowerBoundAfterTwoChoices": lower_bound,
    "reasoning": "There are no curated or higher-scoring choices. Every inventoried candidate is target-eligible and can be first under tie shuffling. Each selected choice blocks at most the recorded maximum through equal titles or symmetric direct exclusions; that count includes itself. Even the union of two such blocked sets leaves a positive number of top-tier candidates, so the default four-option selection cannot descend below this fully inventoried tier.",
    "sampledDraws": 1000,
    "distinctSampledLabels": len(sampled_labels),
    "sampledOutsideInventoriedTier": [],
    "limits": "Bounded to this full All-word pool, four options and the inspected native default acceptCandidate=true selection. This is a Python model plus a finite blocking bound, not native execution, arbitrary partial pools, future content or a semantic-correctness certificate.",
}
out = files / "b180-bonno-proof.json"
assert not out.exists(), out
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps(record, ensure_ascii=False))
