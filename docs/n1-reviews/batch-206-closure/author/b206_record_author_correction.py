"""Rebind the exact source-only qualifier correction, preserving the initial seal."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
OLD, NEW = F / "b206-prepared-v1", F / "b206-prepared-v2"
DRAFT_NEXT = F / "b206-draft-v2"
LOGS = F / "b206-author-qualification-gates"
BASE = "12d2748770667f2a39a975d090d441b1b11e4733"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not NEW.exists() and not LOGS.exists() and not DRAFT_NEXT.exists()
old_receipt = (OLD / "receipt.json").read_bytes()
receipt = json.loads(old_receipt)
changed = []
for name, digest in receipt["draftFiles"].items():
    before = (F / "b206-draft-v1" / name).read_bytes()
    after = (ROOT / name).read_bytes()
    assert sha(before) == digest
    if after != before:
        assert name in {f"kanji/{c}.md" for c in "奎嬉孟宏宥"}
        old_text = before.decode().replace("\r\n", "\n")
        new_text = after.decode().replace("\r\n", "\n")
        assert old_text.split("## Readings\n")[0] == new_text.split("## Readings\n")[0]
        assert old_text.split("## Common words\n")[1] == new_text.split("## Common words\n")[1]
        assert old_text.split("---", 2)[1] == new_text.split("---", 2)[1]
        changed.append({"article": name, "beforeSha256": digest, "afterSha256": sha(after),
                        "scope": "Only the readings-table reference qualifiers and their plain-English definition; metadata and all other sections unchanged."})
assert len(changed) == 5
LOGS.mkdir()
failure = {
    "command": ["python", "-B", "-X", "utf8", "tools/audit_n1_batch.py", "--batch", "206"],
    "exitCode": 1,
    "observedError": "ValueError: Source-only reading unqualified/offered: 奎",
    "cause": "audit_n1_batch.py:824-826 requires the literal source-only marker in every row recorded as sourceOnly. The prose said reference-only but did not satisfy that explicit format condition.",
    "remedy": "Add the marker to all nine unselected rows, define it in plain English, and retain every metadata reading and selected subset. No validator or source policy changed.",
}
(LOGS / "original-failure.json").write_text(json.dumps(failure, ensure_ascii=False, indent=2) + "\n", "utf-8")
for script in ("validate.py", "build_manifest.py"):
    with (LOGS / (script + ".txt")).open("wb") as stream:
        result = subprocess.run([sys.executable, "-B", "-X", "utf8", str(ROOT / "tools" / script)],
                                cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT)
    lines = (LOGS / (script + ".txt")).read_text("utf-8").splitlines()
    print(script, "exit=" + str(result.returncode), "\n" + "\n".join(lines[-5:]), flush=True)
    assert result.returncode == 0
shutil.copytree(OLD, NEW)
for name in receipt["draftFiles"]:
    destination = DRAFT_NEXT / name
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes((ROOT / name).read_bytes())
receipt["status"] = "installed-unpublished-author-candidate"
receipt["draftDirectory"] = DRAFT_NEXT.name
receipt["previousPreparation"] = {"directory": OLD.name, "receiptSha256": sha(old_receipt)}
receipt["authorQualificationCorrection"] = {"failure": failure, "changed": changed}
receipt["draftFiles"] = {name: sha((ROOT / name).read_bytes())
                         for name in receipt["draftFiles"]}
(NEW / "receipt.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n",
                                  "utf-8", newline="\n")
path = ROOT / "docs" / "n1-sources" / "batch-206-progress.json"
ledger = json.loads(path.read_bytes())
assert ledger["sources"]["preparation"]["receiptSha256"] == sha(old_receipt)
ledger["sources"]["preparation"]["receiptSha256"] = sha((NEW / "receipt.json").read_bytes())
ledger["sources"]["authorQualificationCorrection"] = receipt["authorQualificationCorrection"]
path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
with (LOGS / "audit.txt").open("wb") as stream:
    result = subprocess.run([sys.executable, "-B", "-X", "utf8", "tools/audit_n1_batch.py", "--batch", "206"],
                            cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT)
print((LOGS / "audit.txt").read_text("utf-8"))
assert result.returncode == 0
print(json.dumps({"changedReadingSections": len(changed), "sourceOnlyRows": 9,
                  "auditExitCode": result.returncode, "published": False}))
