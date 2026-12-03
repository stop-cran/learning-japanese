"""Reproduce the three remaining direct ambiguities before changing metadata."""
import argparse
import ast
import copy
import hashlib
import json
from pathlib import Path
import random
import subprocess
import sys

parser = argparse.ArgumentParser()
parser.add_argument("label", choices=["red", "green"])
parser.add_argument("--require-fixed", action="store_true")
args = parser.parse_args()
root, files = Path.cwd(), Path(__file__).parent
pairs = [("襲う", "叩く"), ("襲う", "突く"), ("胸襟", "気")]
source = root / "docs/n1-reviews/batch-156-closure/packet/evidence/audits/word_quiz_audit.py"
text = source.read_text("utf-8")
namespace = {"__file__": str(source), "__name__": "b191_semantic_regression"}
sys.argv = [str(source), str(root), *(word for pair in pairs for word in pair)]
exec(compile(text.split("D = n1lib.build_jmdict_cache()")[0], str(source), "exec"), namespace)
helpers = [node for node in ast.parse(text).body
           if isinstance(node, ast.FunctionDef) and node.name in {"excluded", "score"}]
assert len(helpers) == 2
exec(compile(ast.Module(body=helpers, type_ignores=[]), str(source), "exec"), namespace)
port = files / "b173_meaning_regressions.py"
port_text = port.read_text("utf-8")
node = next(node for node in ast.parse(port_text).body
            if isinstance(node, ast.FunctionDef) and node.name == "sampled")
code = ast.get_source_segment(port_text, node)
assert code.count("    assert len(chosen) == 3") == 1
code = code.replace("    assert len(chosen) == 3", "")
env = {"namespace": namespace, "random": random}
exec(compile(code, str(port), "exec"), env)
select, current = env["sampled"], namespace["W"]
before = copy.deepcopy(current)
for left, right in pairs:
    before[left]["excl"] = [word for word in before[left]["excl"] if word != right]
    before[right]["excl"] = [word for word in before[right]["excl"] if word != left]

cases, neutral_cases = [], []
for left, right in pairs:
    names = [left, right, "カメラ", "ホテル"]
    old_partial, new_partial = ({word: pool[word] for word in names} for pool in (before, current))
    for target, forbidden in ((left, right), (right, left)):
        for pool_name, old, new in (("partial", old_partial, new_partial), ("full", before, current)):
            before_hits = after_hits = 0
            counts, old_labels, new_labels = set(), set(), set()
            for seed in range(100):
                old_draw, new_draw = select(old, target, seed), select(new, target, seed)
                before_hits += forbidden in old_draw
                after_hits += forbidden in new_draw
                counts.add(len(new_draw))
                old_labels.update(old_draw)
                new_labels.update(new_draw)
            if pool_name == "partial":
                assert before_hits == 100
            cases.append({
                "pair": [left, right], "pool": pool_name, "poolIds": names if pool_name == "partial" else None,
                "target": target, "forbidden": forbidden, "drawsPerSnapshot": 100,
                "counterfactualHits": before_hits, "currentHits": after_hits,
                "currentWrongChoiceCounts": sorted(counts),
                "newObservedLabels": [{"word": word, "title": current[word]["title"]}
                                      for word in sorted(new_labels - old_labels)],
            })
    pair = {left, right}
    old_hits = sum(pair <= select(old_partial, "カメラ", seed) for seed in range(100))
    new_hits = sum(pair <= select(new_partial, "カメラ", seed) for seed in range(100))
    assert old_hits == 100
    neutral_cases.append({"pair": [left, right], "target": "カメラ", "drawsPerSnapshot": 100,
                          "counterfactualBothHits": old_hits, "currentBothHits": new_hits})

record = {
    "label": args.label, "head": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "initialReviewedSnapshot": "6addb7535f4eed4299e389316620d6cf31bc8fec",
    "pairs": pairs, "fullPoolWords": len(current), "cases": cases, "neutralCases": neutral_cases,
    "runtimePaths": {
        f"words/{word}.md": hashlib.sha256((root / "words" / (word + ".md")).read_bytes()).hexdigest()
        for word in sorted({word for pair in pairs for word in pair})
    },
    "directExclusions": {f"{left}/{right}": namespace["excluded"](current[left], current[right])
                         for left, right in pairs},
    "wordCorpusMetadataSha256": hashlib.sha256(
        json.dumps(current, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest(),
    "nativeRevision": "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5",
    "nativeWordsSha256": hashlib.sha256((files / "b191-native-Words.kt").read_bytes()).hexdigest(),
    "counterfactual": "Current corpus with only the three named direct exclusions removed; each four-word partial pool is tested separately.",
    "limits": "Native-order Python meaning-selector port, not Android execution. Target directions mean each member used as the target; native JpToEn and EnToJp share selection but display different labels. Full-pool draws use seeds 0..99, not exhaustive reachability.",
}
out = files / f"b191-semantic-pairs-{args.label}.json"
assert not out.exists(), out
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "label": args.label, "directExclusions": record["directExclusions"],
    "cases": [{key: value for key, value in row.items() if key != "newObservedLabels"} for row in cases],
    "neutralCases": neutral_cases,
}, ensure_ascii=False, indent=2))
if args.require_fixed:
    assert all(row["currentHits"] == 0 for row in cases), "Ambiguous pairs still appear in the sampled options"
    assert all(row["currentWrongChoiceCounts"] == [2] for row in cases if row["pool"] == "partial")
    assert all(row["currentBothHits"] == 0 for row in neutral_cases)
