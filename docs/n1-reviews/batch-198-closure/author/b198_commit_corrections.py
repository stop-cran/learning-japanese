"""Save the verified correction tree locally; publication still needs confirmation."""
import hashlib
import json
import os
import subprocess
from pathlib import Path

F, root = Path(__file__).parent, Path.cwd()
initial = "181eda62b441b4be3b8df5c191a7a81acfed2cc5"
base = "3011533ca283f8ee0205272ed98da8b37610b61b"
sha = lambda data: hashlib.sha256(data).hexdigest()
load = lambda name: json.loads((F / name).read_bytes())


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args], cwd=root)


assert git("rev-parse", "HEAD").decode().strip() == initial
assert git("rev-parse", "HEAD^").decode().strip() == base
assert not git("diff", "--cached", "--name-only").strip()
expected = {
    "docs/n1-sources/batch-198-progress.json", "manifest.json",
    "kanji/鍛.md", "kanji/鎌.md", "kanji/鎮.md", "words/閲覧.md", "words/闘争.md",
}
actual = git("ls-files", "-m", "-o", "--exclude-standard").decode().splitlines()
assert len(actual) == len(expected) and set(actual) == expected
checks = "b198-review-checks/"
kanji = load(checks + "b198-kanji-meaning-proof.json")
word = load(checks + "b198-meaning-regressions.json")
assert len(kanji["pairs"]) == 103 and len(word["pairs"]) == 125
assert load(checks + "audit-after-ledger-sync.json")["manifestFresh"]
assert load(checks + "b198-meta-delta-3bcb3157f425efb6.json")["newWhole"] == []
assert len(load(checks + "b198-local-proofs.json")["newArticleLintErrors"]) == 17
assert all(row["exit"] == 0 for row in load("b198-review-readability-3bcb3157f425efb6.json")["articles"])
for name in ("b198-word-reading-proof.json", "b198-reverse-kanji.json"):
    assert (F / "b198-review-checks" / name).is_file()
manifest_bytes = (root / "manifest.json").read_bytes()
assert json.loads(manifest_bytes)["contentVersion"] == "3bcb3157f425efb6"
subprocess.run(["python", "-B", "-X", "utf8", "tools\\validate.py"], check=True)
subprocess.run(["python", "-B", "-X", "utf8", "tools\\build_manifest.py"], check=True)
assert (root / "manifest.json").read_bytes() == manifest_bytes
captured = {name: sha((root / name).read_bytes()) for name in sorted(expected)}
git("diff", "--check")
git("-c", "core.autocrlf=false", "add", "--", *sorted(expected))
assert set(git("diff", "--cached", "--name-only").decode().splitlines()) == expected
git("diff", "--cached", "--check")
environment = {**os.environ,
               "GIT_AUTHOR_NAME": "stop-cran", "GIT_AUTHOR_EMAIL": "stop-cran@list.ru",
               "GIT_COMMITTER_NAME": "stop-cran", "GIT_COMMITTER_EMAIL": "stop-cran@list.ru"}
subprocess.run([
    "git", "-c", "core.longpaths=true", "-c", "user.name=stop-cran",
    "-c", "user.email=stop-cran@list.ru",
    "-c", "user.signingkey=D4C9A275A218AF747B787AFA9D94B9D311BD26A7",
    "commit", "-S", "-m",
    "Reconcile B198 quiz labels and standalone explanations\n\n"
    "Replace the ambiguous fixed press option, guard the two broad word labels, "
    "and clarify the metal mnemonic and leading-question idiom. Keep the candidate "
    "unpublished for original-reviewer confirmation.\n\n"
    "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>"
], env=environment, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
head = git("rev-parse", "HEAD").decode().strip()
assert git("rev-parse", "HEAD^").decode().strip() == initial
assert not git("status", "--porcelain").strip()
signature = git("log", "-1", "--format=%H %G? %GK %ce").decode().strip()
assert signature == head + " G 9D94B9D311BD26A7 stop-cran@list.ru"
for name, digest in captured.items():
    assert sha(git("show", head + ":" + name)) == digest, name
bundle = F / ("b198-local-" + head[:12] + ".bundle")
assert not bundle.exists()
git("bundle", "create", str(bundle), base + "..HEAD")
git("bundle", "verify", str(bundle))
record = {"snapshot": head, "initialSnapshot": initial, "baseCommit": base,
          "contentVersion": "3bcb3157f425efb6", "localSignature": signature,
          "capturedCommittedFiles": captured, "publication": False,
          "bundle": bundle.name, "bundleSha256": sha(bundle.read_bytes()),
          "limits": "Local signed recoverability checkpoint, not independent confirmation or public delivery. Raw legacy lint remains red; the synchronized source-audit rerun is retained separately from its original failure."}
out = F / ("b198-local-corrections-" + head[:12] + ".json")
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(record))
