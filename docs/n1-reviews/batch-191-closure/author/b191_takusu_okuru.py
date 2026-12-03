"""Reproduce the direct word-pair finding using the retained native-order port."""
import argparse
import ast
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys

parser = argparse.ArgumentParser()
parser.add_argument("label", choices=["red", "green"])
parser.add_argument("--require-fixed", action="store_true")
args = parser.parse_args()
root = Path.cwd()
files = Path(__file__).parent
source = root / "docs/n1-reviews/batch-156-closure/packet/evidence/audits/word_quiz_audit.py"
text = source.read_text("utf-8")
prefix = text.split("D = n1lib.build_jmdict_cache()")[0]
tree = ast.parse(text)
functions = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in {"excluded", "score"}]
assert len(functions) == 2
namespace = {"__file__": str(source), "__name__": "b191_pair_regression"}
sys.argv = [str(source), str(root), "託す", "送る"]
exec(compile(prefix, str(source), "exec"), namespace)
exec(compile(ast.Module(body=functions, type_ignores=[]), str(source), "exec"), namespace)
port = files / "b173_meaning_regressions.py"
tree = ast.parse(port.read_text("utf-8"))
sampled = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "sampled")
code = ast.get_source_segment(port.read_text("utf-8"), sampled)
assert code.count("def sampled(pool, target, seed):") == 1
assert code.count("    assert len(chosen) == 3") == 1
code = code.replace("    assert len(chosen) == 3", "")
env = {"namespace": namespace, "random": __import__("random")}
exec(compile(code, str(port), "exec"), env)
select = env["sampled"]
current = namespace["W"]
counterfactual = copy.deepcopy(current)
counterfactual["託す"]["excl"] = [w for w in current["託す"]["excl"] if w != "送る"]
counterfactual["送る"]["excl"] = [w for w in current["送る"]["excl"] if w != "託す"]
names = ["カメラ", "ホテル", "託す", "送る"]
old_partial = {w: counterfactual[w] for w in names}
new_partial = {w: current[w] for w in names}
cases = []
for target, forbidden in (("託す", "送る"), ("送る", "託す")):
    for label, old, new in (("partial", old_partial, new_partial),
                            ("full", counterfactual, current)):
        before, after, wrong_counts = [], [], set()
        observed_before, observed_after = set(), set()
        for seed in range(100):
            old_draw, new_draw = select(old, target, seed), select(new, target, seed)
            before.append(forbidden in old_draw)
            after.append(forbidden in new_draw)
            wrong_counts.add(len(new_draw))
            observed_before.update(old_draw)
            observed_after.update(new_draw)
        if label == "partial":
            assert all(before)
        cases.append({
            "pool": label, "target": target, "forbidden": forbidden,
            "drawsPerSnapshot": 100, "counterfactualHits": sum(before),
            "currentHits": sum(after), "currentWrongChoiceCounts": sorted(wrong_counts),
            "newObservedLabels": [
                {"word": w, "title": current[w]["title"]}
                for w in sorted(observed_after - observed_before)
            ],
        })
both_before = both_after = 0
for seed in range(100):
    pair = {"託す", "送る"}
    both_before += pair <= select(old_partial, "カメラ", seed)
    both_after += pair <= select(new_partial, "カメラ", seed)
assert both_before == 100
record = {
    "label": args.label,
    "head": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "runtimePaths": {
        "words/" + word + ".md": hashlib.sha256((root / "words" / (word + ".md")).read_bytes()).hexdigest()
        for word in ("託す", "送る")
    },
    "wordCorpusMetadataSha256": hashlib.sha256(
        json.dumps(current, ensure_ascii=False, sort_keys=True).encode("utf-8")
    ).hexdigest(),
    "nativeRevision": "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5",
    "nativeWordsSha256": hashlib.sha256((files / "b191-native-Words.kt").read_bytes()).hexdigest(),
    "directExclusion": namespace["excluded"](current["託す"], current["送る"]),
    "partialPool": names, "fullPoolWords": len(current), "cases": cases,
    "wrongChoicePair": {"target": "カメラ", "drawsPerSnapshot": 100,
                        "counterfactualBothHits": both_before, "currentBothHits": both_after},
    "counterfactual": "Current metadata with only the direct 託す/送る exclusion removed. Red current tree is the initial reviewed candidate; green current tree is the working correction.",
    "limits": "Meaning-only Python port of inspected native selection order, not native execution or arbitrary-pool certification. Full-pool draws use seeds 0..99; the partial fixture has exactly the four named cards.",
}
out = files / f"b191-takusu-okuru-{args.label}.json"
assert not out.exists(), out
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps(record, ensure_ascii=True))
if args.require_fixed:
    assert record["directExclusion"], "Missing direct 託す/送る exclusion"
    assert all(c["currentHits"] == 0 for c in cases)
    assert all(c["currentWrongChoiceCounts"] == [2] for c in cases if c["pool"] == "partial")
    assert both_after == 0
