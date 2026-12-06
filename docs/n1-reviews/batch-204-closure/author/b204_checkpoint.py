"""Commit only the inspected B204 candidate locally, with the owner's valid identity."""
from pathlib import Path
import hashlib
import json
import subprocess

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
KEY = "D4C9A275A218AF747B787AFA9D94B9D311BD26A7"
EMAIL = "stop-cran@list.ru"


def git(*args):
    return subprocess.check_output(["git", "-c", "core.quotepath=false", *args], cwd=ROOT)


assert git("rev-parse", "HEAD").decode().strip() == BASE
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert not git("diff", "--cached", "--name-only").strip(), "Unrelated staged work must be preserved."
assert subprocess.check_output(["gh", "api", "user", "--jq", ".login"]).decode().strip() == "stop-cran"
keys = json.loads(subprocess.check_output(["gh", "api", "users/stop-cran/gpg_keys"]))
registered = [k for k in keys if k["key_id"] == KEY[-16:]]
assert len(registered) == 1 and registered[0]["can_sign"]
assert any(e["email"] == EMAIL and e["verified"] for e in registered[0]["emails"])
ledger = json.loads((ROOT / "docs" / "n1-sources" / "batch-204-progress.json").read_bytes())
assert ledger["membership"] == list("佑倖倭偲匡叡") and not ledger["published"] and not ledger["reviewClosed"]
expected = {"manifest.json"}
expected.update(f"kanji/{c}.md" for c in ledger["membership"])
expected.update(f"strokes/{c}.json" for c in ledger["membership"])
expected.update(r["article"] for r in ledger["supportMappings"] if r["newArticle"])
expected.update(r["article"] for r in ledger["changedReusedPassages"])
expected.update(p.relative_to(ROOT).as_posix() for p in (ROOT / "docs" / "n1-sources").glob("batch-204-*"))
expected.update(p.relative_to(ROOT).as_posix()
                for p in (ROOT / "docs" / "n1-reviews" / "batch-204-author").rglob("*") if p.is_file())
assert len(expected) == 58
status = git("status", "--porcelain=v1", "--untracked-files=all", "-z").decode("utf-8").split("\0")
observed = {}
for entry in filter(None, status):
    assert entry[:2] in (" M", "??"), entry
    observed[entry[3:]] = entry[:2]
assert set(observed) == expected, {"missing": sorted(expected - observed.keys()),
                                   "unexpected": sorted(observed.keys() - expected)}
before = {name: hashlib.sha256(ROOT.joinpath(*name.split("/")).read_bytes()).hexdigest()
          for name in expected}
git("add", "--", *sorted(expected))
assert set(git("diff", "--cached", "--name-only", "-z").decode("utf-8").split("\0")) - {""} == expected
git("-c", "core.whitespace=blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol",
    "diff", "--cached", "--check")
assert all(hashlib.sha256(ROOT.joinpath(*name.split("/")).read_bytes()).hexdigest() == digest
           for name, digest in before.items())
git("-c", "user.name=stop-cran", "-c", f"user.email={EMAIL}", "-c", f"user.signingkey={KEY}",
    "commit", "--quiet", "-S", "-m", "Checkpoint six-member N1 B204 author draft",
    "-m", "Freeze six kanji, six supporting articles, reciprocal links and source-backed author evidence for blind independent review. This is a local recovery checkpoint, not accepted or published delivery.",
    "-m", "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>")
head = git("rev-parse", "HEAD").decode().strip()
assert git("rev-parse", "HEAD^").decode().strip() == BASE
fields = git("show", "-s", "--format=%an%x00%ae%x00%cn%x00%ce%x00%G?%x00%GK", head).decode().strip().split("\0")
assert fields == ["stop-cran", EMAIL, "stop-cran", EMAIL, "G", KEY[-16:]], fields
assert not git("status", "--porcelain").strip()
receipt = {"commit": head, "parent": BASE, "fileCount": len(expected), "localSignature": fields[-2:],
           "registeredCommitterIdentityMatched": True, "workingTreeHashes": before,
           "published": False, "independentReviews": [], "contentVersion": "5026189a7eeb2065"}
out = F / ("b204-local-checkpoint-" + head[:12] + ".json")
assert not out.exists()
out.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"commit": head, "files": len(expected), "localSignature": "G",
                  "workingTree": "clean", "publication": "not pushed"}))
