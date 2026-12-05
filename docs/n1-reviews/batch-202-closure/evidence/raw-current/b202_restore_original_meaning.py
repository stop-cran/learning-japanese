"""Reproduce the displaced initial proof and restore it only on an exact hash match."""
import ast
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import yaml

F = Path(__file__).parent
ROOT = Path.cwd()
OUT = F / "b202-confirm-check-recovery"
INITIAL = "92667b1f6e4b3459db0bc38f0417984b0c548886"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
blob = lambda name: subprocess.check_output(["git", "show", f"{INITIAL}:{name}"])
bindings = json.loads((F / "b202-mechanical-92667b1f6e4b" / "proof-bindings-01.txt").read_bytes())
expected = bindings["inputs"]["b202-meaning-regressions.json"]
displaced = F / "b202-meaning-regressions.json"
assert displaced.read_bytes() == (OUT / "misrouted-3847.json").read_bytes()

initial_manifest = json.loads(blob("manifest.json"))
word_hashes = {name: digest for name, digest in initial_manifest["files"].items()
               if name.startswith("words/") and name.endswith(".md")}
actual_names = {"words/" + p.name for p in (ROOT / "words").glob("*.md")}
assert set(word_hashes) == actual_names and len(word_hashes) == 5791
changed = []
exclusions = {}
for name, digest in word_hashes.items():
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    if sha(raw) == digest:
        continue
    old = blob(name)
    assert sha(old) == digest
    old_fm = yaml.safe_load(old.decode("utf-8").split("---", 2)[1])
    now_fm = yaml.safe_load(raw.decode("utf-8").split("---", 2)[1])
    different = {key for key in old_fm.keys() | now_fm.keys()
                 if old_fm.get(key) != now_fm.get(key)}
    if different:
        assert name == "words/一之宮.md" and different == {"quiz_exclusions"}
        assert now_fm["quiz_exclusions"] == old_fm["quiz_exclusions"] + ["神宮"]
        exclusions["一之宮"] = old_fm["quiz_exclusions"]
    changed.append(name)
assert sorted(changed) == sorted([
    "words/一之宮.md", "words/也.md", "words/にわたって.md",
    "words/心頭を滅却すれば火も亦涼し.md",
])
assert set(exclusions) == {"一之宮"}
ledger_raw = blob("docs/n1-sources/batch-202-progress.json")
initial_ledger = json.loads(ledger_raw)
(OUT / "initial-ledger.json").write_bytes(ledger_raw)

entry = F / "b202-word-meaning-effective.py"
assert sha(entry.read_bytes()) == bindings["inputs"][entry.name]
source = entry.read_text("utf-8")
tails = []
stages = []
sys.argv = [str(entry), "word-meaning"]
for depth in range(3):
    tree = ast.parse(source)
    calls = [node for node in tree.body
             if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call)
             and isinstance(node.value.func, ast.Name) and node.value.func.id == "exec"]
    assert len(calls) == 1
    call = calls[0]
    nested = call.value.args[0]
    assert isinstance(nested, ast.Call) and nested.func.id == "compile"
    assert isinstance(nested.args[0], ast.Name) and nested.args[0].id == "source"
    lines = source.splitlines(keepends=True)
    scope = {"__file__": str(entry), "__name__": "proof_expansion"}
    stages.append(sha(source.encode("utf-8")))
    exec(compile("".join(lines[:call.lineno - 1]), str(entry), "exec"), scope)
    tails.insert(0, "".join(lines[call.end_lineno:]))
    source = scope["source"]
source += "\n" + "\n".join(tails)
assert 'exec(compile(code, str(source), "exec"), namespace)' in source

before = 'ledger = json.loads((root / "docs/n1-sources/batch-202-progress.json").read_bytes())'
assert source.count(before) == 1
source = source.replace(before, "ledger = _initial_ledger")
before = "before = copy.deepcopy(current)"
assert source.count(before) == 1
source = source.replace(before, '''for recovered_word, old_exclusions in _recovered_exclusions.items():
    current[recovered_word]["excl"] = old_exclusions[:]
before = copy.deepcopy(current)''')
before = 'files / "b202-meaning-regressions.json"'
assert source.count(before) == 3
source = source.replace(before, 'files / "b202-confirm-check-recovery" / "reproduced-initial.json"')
generated = OUT / "replay-effective.py"
generated.write_text(source, "utf-8", newline="\n")
scope = {"__file__": str(entry), "__name__": "initial_proof_replay",
         "_initial_ledger": initial_ledger, "_recovered_exclusions": exclusions}
exec(compile(source, str(generated), "exec"), scope)

reproduced = (OUT / "reproduced-initial.json").read_bytes()
assert sha(reproduced) == expected, (sha(reproduced), expected)
displaced.write_bytes(reproduced)
record = {
    "initialSnapshot": INITIAL,
    "initialContentVersion": initial_manifest["contentVersion"],
    "expectedFrozenSha256": expected,
    "reproducedSha256": sha(reproduced),
    "restoredByteIdentically": True,
    "allWordInputsChecked": len(word_hashes),
    "bodyOnlyChanges": [name for name in changed if name != "words/一之宮.md"],
    "metadataRestoredInMemory": {"一之宮": {"quiz_exclusions": exclusions["一之宮"]}},
    "initialLedgerSha256": sha(ledger_raw),
    "outerGeneratorSha256": sha(entry.read_bytes()),
    "expandedStageSha256": stages,
    "effectiveReplaySha256": sha(generated.read_bytes()),
    "method": "Replayed the preserved generator with the exact initial ledger and in-memory initial exclusion list. All other current word inputs match initial hashes or have verified identical front matter. The repository was not edited.",
    "custodyLimit": "The original raw proof was overwritten by shell3847. This file is a deterministic byte-identical reconstruction, not a surviving original copy. Initial packet, its proof digest and its captured evidence were unchanged.",
}
(OUT / "original-recovery.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                           "utf-8", newline="\n")
print(json.dumps({"restored": True, "sha256": expected, "wordInputs": len(word_hashes)}))
