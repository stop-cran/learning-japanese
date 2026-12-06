"""Seal the retained prose correction and rerun the canonical author checks."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
OLD, NEW = F / "b206-prepared-v2", F / "b206-prepared-v3"
DRAFT, LOGS = F / "b206-draft-v3", F / "b206-author-final-gates-v1"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
dump = lambda value: json.dumps(value, ensure_ascii=False, indent=2) + "\n"
BASE = "12d2748770667f2a39a975d090d441b1b11e4733"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert subprocess.check_output(["git", "rev-parse", "origin/main"]).decode().strip() == BASE
assert not any(p.exists() for p in (NEW, DRAFT, LOGS))
old_raw = (OLD / "receipt.json").read_bytes()
receipt = json.loads(old_raw)
changed = []
for name, digest in receipt["draftFiles"].items():
    before = (F / "b206-draft-v2" / name).read_bytes()
    after = (ROOT / name).read_bytes()
    assert sha(before) == digest
    if before != after:
        assert name == "kanji/奎.md", name
        left, right = (raw.decode().replace("\r\n", "\n") for raw in (before, after))
        assert left.split("## Meaning and origin")[0] == right.split("## Meaning and origin")[0]
        assert left.split("## Readings")[1] == right.split("## Readings")[1]
        changed.append({"article": name, "beforeSha256": digest, "afterSha256": sha(after),
                        "scope": "Clarify that 圭 alone supplies the phonetic role. All metadata and all other sections are unchanged."})
assert len(changed) == 1
LOGS.mkdir()
for script, args, log in (
    ("validate.py", [], "validate.txt"),
    ("build_manifest.py", [], "manifest.txt"),
):
    with (LOGS / log).open("wb") as stream:
        result = subprocess.run([sys.executable, "-B", "-X", "utf8", str(ROOT / "tools" / script), *args],
                                stdout=stream, stderr=subprocess.STDOUT)
    print((LOGS / log).read_text("utf-8-sig"), end="", flush=True)
    assert result.returncode == 0
shutil.copytree(OLD, NEW)
for name in receipt["draftFiles"]:
    destination = DRAFT / name
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes((ROOT / name).read_bytes())
receipt["draftDirectory"] = DRAFT.name
receipt["previousPreparation"] = {"directory": OLD.name, "receiptSha256": sha(old_raw)}
receipt["authorDocumentRevision"] = {
    "changed": changed,
    "retained": "Only the 奎 sound-element clarification. The four table conversions were rejected after actual mobile inspection; all four word files equal draft-v2 byte for byte.",
    "reviewStatus": "Independent review and publication pending.",
}
receipt["draftFiles"] = {name: sha((ROOT / name).read_bytes()) for name in receipt["draftFiles"]}
(NEW / "receipt.json").write_text(dump(receipt), "utf-8", newline="\n")
ledger_path = ROOT / "docs" / "n1-sources" / "batch-206-progress.json"
ledger = json.loads(ledger_path.read_bytes())
assert ledger["sources"]["preparation"]["receiptSha256"] == sha(old_raw)
ledger["sources"]["preparation"].update({"receiptSha256": sha((NEW / "receipt.json").read_bytes()),
                                       "directory": NEW.name, "draftDirectory": DRAFT.name})
ledger["sources"]["authorDocumentRevision"] = receipt["authorDocumentRevision"]
ledger_path.write_text(dump(ledger), "utf-8", newline="\n")
with (LOGS / "audit.txt").open("wb") as stream:
    result = subprocess.run([sys.executable, "-B", "-X", "utf8", "tools/audit_n1_batch.py", "--batch", "206"],
                            stdout=stream, stderr=subprocess.STDOUT)
print((LOGS / "audit.txt").read_text("utf-8-sig"), flush=True)
assert result.returncode == 0
lint = Path(r"C:\Users\romanko\AppData\Local\agency\plugins\sessions\agency-plugin-dYNBCCzNvCf0qdn8.p29100\root-1\ada-katana\lib\ada_readability.py")
lint_results = []
for name in sorted(n for n in receipt["draftFiles"] if n.endswith(".md")):
    result = subprocess.run([sys.executable, "-B", "-X", "utf8", str(lint), "lint",
                             "--file", str(ROOT / name), "--kind", "doc"], capture_output=True)
    record = {"article": name, "rawSha256": sha((ROOT / name).read_bytes()),
              "exitCode": result.returncode, "output": result.stdout.decode("utf-8-sig"),
              "stderr": result.stderr.decode("utf-8-sig")}
    lint_results.append(record)
(LOGS / "readability.json").write_text(dump(lint_results), "utf-8", newline="\n")
assert len(lint_results) == 12 and all(row["exitCode"] == 0 for row in lint_results), lint_results
manifest = json.loads((ROOT / "manifest.json").read_bytes())
print(dump({"contentVersion": manifest["contentVersion"], "readabilityArticles": len(lint_results),
            "changedSinceV2": changed, "published": False}))
