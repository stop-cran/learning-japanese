"""Compose the unchanged single-batch audit with the separately reviewed forward repair."""
import copy
import hashlib
import io
import json
import os
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

F = Path(__file__).parent
ROOT = Path.cwd()
RECONCILED = "77ef93f46d47e922c18170c961f77454fe8422e3"
FINAL = "78a7e23033119d306e842fc7bfc65ad1d7c92723"
git = lambda *a: subprocess.check_output(["git", *a], cwd=ROOT)
sha = lambda b: hashlib.sha256(b).hexdigest()
assert git("rev-parse", "HEAD").decode().strip() == FINAL
assert not git("status", "--porcelain")
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import audit, runtime_delta

audit_source = git("show", RECONCILED + ":tools/audit_n1_batch.py")
assert audit_source == git("show", FINAL + ":tools/audit_n1_batch.py")
ledger = json.loads(git("show", RECONCILED + ":docs/n1-sources/batch-195-progress.json"))
base = ledger["baseCommit"]
before = json.loads(git("show", base + ":manifest.json"))
middle = json.loads(git("show", RECONCILED + ":manifest.json"))
after = json.loads(git("show", FINAL + ":manifest.json"))
batch_additions = {f"{kind}/{ch}.{ext}" for ch in ledger["membership"]
                   for kind, ext in (("kanji", "md"), ("strokes", "json"))}
batch_additions |= {r["article"] for r in ledger["supportMappings"] + ledger["supplementaryMappings"]
                    if r["newArticle"]}
batch_changes = {r["article"] for r in ledger["changedReusedPassages"]}
repair_additions = {"words/虞美人草.md"}
repair_changes = {f"kanji/{ch}.md" for ch in "虞美人草"}
assert not (batch_additions | batch_changes) & (repair_additions | repair_changes)
runtime_delta(before, middle, batch_additions, batch_changes)
runtime_delta(middle, after, repair_additions, repair_changes)
runtime_delta(before, after, batch_additions | repair_additions, batch_changes | repair_changes)
for name in batch_additions | batch_changes:
    assert git("show", RECONCILED + ":" + name) == git("show", FINAL + ":" + name), name
for name in ("source-index.json", "baseline-word-candidates.json",
             "batch-195-progress.json", "batch-195-membership.json"):
    path = "docs/n1-sources/" + name
    assert git("show", RECONCILED + ":" + path) == git("show", FINAL + ":" + path), path

# The stock auditor requires one batch's exact delta, so run it on that exact commit,
# not on a modified in-memory ledger or a relaxed runtime_delta implementation.
os.environ["GIT_DIR"] = git("rev-parse", "--absolute-git-dir").decode().strip()
with tempfile.TemporaryDirectory(prefix="b195-exact-audit-", dir=F) as temporary:
    scratch = Path(temporary)
    with tarfile.open(fileobj=io.BytesIO(git("archive", RECONCILED))) as archive:
        archive.extractall(scratch, filter="data")
    source_paths = ["docs/n1-sources/source-index.json", "docs/n1-sources/baseline-word-candidates.json",
                    "docs/n1-sources/batch-195-progress.json", "docs/n1-sources/batch-195-membership.json"]
    for row in ledger["dictionaryPackets"]:
        source_paths += ["docs/n1-sources/" + row["selection"], "docs/n1-sources/" + row["xml"]]
    for name in set(source_paths):
        destination = scratch / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(git("show", RECONCILED + ":" + name))
    stock = audit(scratch, "195")
assert stock["manifestFresh"] and stock["exactBaseRuntimePreservedOutsideRecordedChanges"]
acceptance_path = F / "b195-integrated-issue71-acceptance.json"
subprocess.run([sys.executable, "-B", "-X", "utf8",
                str(ROOT / "docs/n1-reviews/issue-071-forward/verify.py"), "check", str(ROOT),
                str(F / "n1-inputs/JMdict_e.gz"), str(acceptance_path)], cwd=ROOT, check=True)
acceptance = json.loads(acceptance_path.read_bytes())
assert acceptance["contentVersion"] == after["contentVersion"]
assert acceptance["eligibleForwardSupportMappings"] == 1 and acceptance["newKanjiCount"] == 0

# A third, undeclared runtime addition must still fail the composed exact-delta check.
mutation = copy.deepcopy(after)
mutation["files"]["words/undeclared-audit-probe.md"] = "0" * 64
try:
    runtime_delta(before, mutation, batch_additions | repair_additions, batch_changes | repair_changes)
except ValueError as error:
    assert str(error) == "Runtime additions differ from this batch"
else:
    raise AssertionError("Unexpected additions must remain rejected")
result = {
    "snapshot": FINAL, "batchSnapshot": RECONCILED, "baseCommit": base,
    "contentVersion": after["contentVersion"], "unalteredAuditorSha256": sha(audit_source),
    "stockBatchAudit": stock, "forwardRepairAcceptance": acceptance,
    "composedRuntimeDelta": {"added": len(batch_additions | repair_additions),
                             "changed": len(batch_changes | repair_changes), "removed": 0},
    "batchRuntimeBytesUnchangedAtIntegratedHead": True,
    "undeclaredAdditionRejected": True,
    "limits": "Raw audit_n1_batch --batch 195 on the integrated tree rejects the separate repair, "
              "as its single-batch exact-delta contract requires. This is an explicit compositional "
              "audit: unchanged stock audit on exact 77ef93f4, exact disjoint runtime deltas into "
              "78a7e230, and the independently reviewed issue-71 acceptance check. No audit "
              "condition or frozen batch ledger was weakened. Not linguistic or device acceptance.",
}
(F / "b195-integrated-audit.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps(result, ensure_ascii=False))
