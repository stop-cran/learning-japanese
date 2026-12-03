"""Replay the retained word proof without overwriting its initial evidence."""
import ast
import hashlib
import json
from pathlib import Path
import subprocess

files = Path(__file__).parent
output = files / "b191-meaning-regressions-review-correction.json"
original = files / "b191-meaning-regressions.json"
assert not output.exists(), output
original_bytes = original.read_bytes()
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
assert head == "6addb7535f4eed4299e389316620d6cf31bc8fec"
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
source = (files / "b190_meaning_regressions.py").read_text("utf-8")
source = source.replace("b190", "b191").replace("B190", "B191").replace("batch-190", "batch-191")
source = source.replace("eighteen new words", "seventeen new words")
old = '== {("バランス", "均衡")}'
assert source.count(old) == 1
source = source.replace(
    old, '== {pair for pair in pairs if before[pair[0]]["title"] == before[pair[1]]["title"]}'
)

# Expand the two inspected adapters, stopping before either executes its proof.
for name in ("b190_meaning_regressions.py", "b176_meaning_regressions.py"):
    tree = ast.parse(source)
    last = tree.body[-1]
    assert isinstance(last, ast.Expr) and isinstance(last.value, ast.Call)
    assert isinstance(last.value.func, ast.Name) and last.value.func.id == "exec"
    scope = {"__file__": str(files / name), "__name__": "prepare_word_proof"}
    exec(compile(ast.Module(tree.body[:-1], type_ignores=[]), str(files / name), "exec"), scope)
    source = scope["source"]
assert source.count("b191-meaning-regressions.json") == 2
source = source.replace("b191-meaning-regressions.json", output.name)
assert original.read_bytes() == original_bytes
scope = {"__file__": str(files / "b191-word-meaning-review-correction.py"),
         "__name__": "replay_word_proof"}
exec(compile(source, scope["__file__"], "exec"), scope)
assert original.read_bytes() == original_bytes
record = json.loads(output.read_bytes())
manifest_bytes = subprocess.check_output(["git", "show", head + ":manifest.json"])
record.update({
    "snapshot": head,
    "contentVersion": json.loads(manifest_bytes)["contentVersion"],
    "manifestSha256": hashlib.sha256(manifest_bytes).hexdigest(),
    "correctedTree": head,
    "nativeRevision": "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5",
    "nativeSourceSha256": hashlib.sha256((files / "b191-native-Words.kt").read_bytes()).hexdigest(),
    "originalEvidenceUnchangedSha256": hashlib.sha256(original_bytes).hexdigest(),
    "expandedProofSourceSha256": hashlib.sha256(source.encode("utf-8")).hexdigest(),
})
output.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "snapshot": head, "contentVersion": record["contentVersion"],
    "directPairs": len(record["pairs"]),
    "directionalPartialFixtures": len(record["partialPoolChecks"]),
    "distinctTargetVectors": len({row["target"] for row in record["targets"]}),
    "originalEvidencePreserved": original.read_bytes() == original_bytes,
}))
