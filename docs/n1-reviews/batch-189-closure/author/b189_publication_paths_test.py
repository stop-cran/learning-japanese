"""Verify publication addresses B189 before permitting its signed publication."""
import hashlib
import json
import runpy
import sys
from pathlib import Path

files = Path(__file__).parent
root = Path.cwd()
sys.path.insert(0, str(files))
sources = []


def audit(event, args):
    if event == "compile" and str(args[1]).endswith("b189-publication-effective.py"):
        sources.append(args[0].decode("utf-8") if isinstance(args[0], bytes) else args[0])


sys.addaudithook(audit)
namespace = runpy.run_path(str(files / "b189_publish.py"), run_name="inspection_only")
assert namespace["LEDGER"] == "docs/n1-sources/batch-189-progress.json"
assert namespace["CLOSURE"] == "docs/n1-reviews/batch-189-closure"
assert namespace["PUB"] == "docs/n1-reviews/batch-189-publication"
assert len(sources) == 1
assert '"--batch", "189"' in sources[0]
assert "batch-188" not in sources[0] and "batch-181" not in sources[0]
assert "from b188_ci_run import discover_ci" in sources[0]

closure = root / namespace["CLOSURE"]
inventory_path = closure / "capture-inventory.json"
inventory = json.loads(inventory_path.read_bytes())
original = closure / "author/b189_publish.py"
assert original.read_bytes() != (files / "b189_publish.py").read_bytes()
record = {
    "snapshot": "ac362b4a642ba9f97fc14feae4636b61cddbd013",
    "failure": "The first publication attempt retained a numeric188 substitution in a nested adapter and selected B188's already-published ledger. Its status guard stopped before staging, signing or pushing.",
    "remedy": "Correct the numeric target to189 and inspect the generated constants and batch CLI argument without invoking main.",
    "verifiedTargets": {name: namespace[name] for name in ("LEDGER", "CLOSURE", "PUB")},
    "originalHelper": "author/b189_publish.py",
    "correctedHelper": "author/b189_publish_corrected.py",
    "test": "author/b189_publication_paths_test.py",
    "runtimeChanges": False,
}
payloads = {
    "author/b189_publish_corrected.py": (files / "b189_publish.py").read_bytes(),
    "author/b189_publication_paths_test.py": Path(__file__).read_bytes(),
    "author/publication-path-correction.json":
        (json.dumps(record, indent=2) + "\n").encode("utf-8"),
}
for relative in payloads:
    assert relative not in inventory["files"] and not (closure / relative).exists()
for relative, data in payloads.items():
    (closure / relative).write_bytes(data)
    inventory["files"][relative] = {
        "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
    }
inventory_path.write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                          "utf-8", newline="\n")
print(json.dumps({"verifiedTargets": record["verifiedTargets"],
                  "originalAttemptPreserved": True,
                  "capturedFiles": len(inventory["files"])}))
