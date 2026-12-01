"""Reproduce the four proposed B171 meaning exclusions with the retained port."""
import ast
import json
import sys
from pathlib import Path

root = Path.cwd()
phase = sys.argv[1]
pairs = [("把握", "抑制"), ("把握", "支配"), ("扶養", "応援"), ("扶養", "維持")]
port = root / "docs/n1-reviews/batch-156-closure/packet/evidence/audits/word_quiz_audit.py"
sys.argv = [str(port), str(root)]
tree = ast.parse(port.read_text("utf-8"), filename=str(port))
prefix = []
for node in tree.body:
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name) and node.value.func.id == "print":
        break
    prefix.append(node)
mod = {"__name__": "focused_word_quiz_audit"}
exec(compile(ast.Module(body=prefix, type_ignores=[]), str(port), "exec"), mod)
words = mod["W"]
records = []
for left, right in pairs:
    for target, candidate in ((left, right), (right, left)):
        t, c = words[target], words[candidate]
        curated, _, _, need, threshold, scored = mod["meaning"](t)
        reached = candidate in {row["word"] for row in curated}
        reached |= threshold is not None and need > 0 and any(
            row["word"] == candidate and score >= threshold for score, row in scored
        )
        records.append({"target": target, "label": t["title"], "candidate": candidate,
                        "candidateLabel": c["title"], "directlyExcluded": mod["excluded"](t, c),
                        "reachable": bool(reached), "lastSlotScore": threshold})
        if phase == "after":
            assert mod["excluded"](t, c) and not reached, records[-1]
entries = {}
for word in sorted({word for pair in pairs for word in pair}):
    entries[word] = [{"entryId": eid, **entry} for eid, entry in mod["E"].items() if any(form[0] == word for form in entry["k"])]
record = {"phase": phase, "meaningDirectionsShareOptions": True, "pairs": records,
          "completeDictionaryFamilies": entries,
          "limits": "Retained Python port, not live Android execution. An English gloss shared by a secondary sense is not an unrestricted Japanese substitution rule."}
out = Path(__file__).parent / f"b171-word-pairs-{phase}.json"
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps(record, ensure_ascii=False, indent=2))
