"""Install only the sealed B205 candidate into the isolated, unpublished branch."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "03ab49d3433cd84540495b3de317877f33a68f0f"
old_preparation, preparation = F / "b205-prepared-v2", F / "b205-prepared-v3"
draft, original = F / "b205-draft-v1", F / "b205-author-round0"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not subprocess.check_output(["git", "status", "--porcelain"])
assert not preparation.exists()
receipt_raw = (old_preparation / "receipt.json").read_bytes()
receipt = json.loads(receipt_raw)
changed = []
for name, digest in receipt["draftFiles"].items():
    before, after = (original / name).read_bytes(), (draft / name).read_bytes()
    assert sha(before) == digest
    if before != after:
        assert name == "words/快哉.md"
        a = "[満悦](満悦.md) (まんえつ) concerns being very pleased or satisfied."
        b = "[満悦](満悦.md) (まんえつ) expresses delight or satisfaction."
        assert before.decode().count(a) == 1
        assert before.decode().replace(a, b, 1).encode() == after
        changed.append({"article": name, "beforeSha256": digest, "afterSha256": sha(after),
                        "reason": "Remove the measured filler 'very' without changing the overlapping delight/satisfaction claim."})
assert len(changed) == 1
shutil.copytree(old_preparation, preparation)
receipt["previousPreparation"] = {
    "directory": old_preparation.name, "receiptSha256": sha(receipt_raw),
    "scope": "All source, identity and metadata checks are carried unchanged. Only the exact recorded prose edit follows the initial seal.",
}
receipt["authorReadabilityEdit"] = changed
receipt["draftFiles"] = {name: sha((draft / name).read_bytes()) for name in receipt["draftFiles"]}
(preparation / "receipt.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n",
                                        "utf-8", newline="\n")
before_manifest = json.loads(subprocess.check_output(["git", "show", BASE + ":manifest.json"]))
for name in receipt["draftFiles"]:
    destination = ROOT / name
    if name in before_manifest["files"]:
        old = subprocess.check_output(["git", "show", BASE + ":" + name])
        assert destination.read_bytes().replace(b"\r\n", b"\n") == old.replace(b"\r\n", b"\n"), name
    else:
        assert not destination.exists(), name
for name, digest in receipt["draftFiles"].items():
    raw = (draft / name).read_bytes()
    assert sha(raw) == digest
    (ROOT / name).write_bytes(raw)
logs = F / "b205-install-gates-v1"
logs.mkdir(exist_ok=False)
for script in ("validate.py", "build_manifest.py"):
    with (logs / (script + ".txt")).open("wb") as stream:
        proc = subprocess.run([sys.executable, "-B", "-X", "utf8", str(ROOT / "tools" / script)],
                              cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT)
    lines = (logs / (script + ".txt")).read_text("utf-8").splitlines()
    print(script, "exit=" + str(proc.returncode), "\n" + "\n".join(lines[-5:]), flush=True)
    assert proc.returncode == 0, script
after_manifest = json.loads((ROOT / "manifest.json").read_bytes())
new = set(after_manifest["files"]) - set(before_manifest["files"])
modified = {name for name in before_manifest["files"]
            if before_manifest["files"][name] != after_manifest["files"][name]}
assert len(new) == 19
assert modified == {f"kanji/{c}.md" for c in "快木納角"}
print(json.dumps({"runtimeAdditions": len(new), "changedExisting": sorted(modified),
                  "contentVersion": after_manifest["contentVersion"], "published": False}, ensure_ascii=False))
