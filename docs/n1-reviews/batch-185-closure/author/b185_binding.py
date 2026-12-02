"""Freeze the one-field source repair and explain raw versus canonical hashes."""
import copy
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

from b171_panel import chunks

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b185-panel-state.json").read_bytes())
packet = Path(state["packet"])
runs = files / "b185-review-runs"
learner = (runs / "followup-snapshot").read_text("ascii").strip()
ledger_path = "docs/n1-sources/batch-185-progress.json"


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false",
         "-c", "core.quotepath=false", *args])


def sha(data):
    return hashlib.sha256(data).hexdigest()


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


def freeze():
    assert git("rev-parse", "HEAD").decode().strip() == learner
    assert not git("diff", "--cached", "--name-only").strip()
    assert not git("ls-files", "--others", "--exclude-standard").strip()
    assert git("diff", "--name-only").decode().splitlines() == [ledger_path]
    before = json.loads(git("show", learner + ":" + ledger_path))
    after = json.loads((root / ledger_path).read_bytes())
    expected = copy.deepcopy(before)
    row = next(r for r in expected["readingDispositions"]
               if r["kanji"] == "竜" and r["reading"] == "リョウ")
    old_reason = row["reason"]
    row["reason"] = old_reason.replace(
        "Source-only here; the linked &竜 article uses たつ as primary.",
        "Source-only recognition here; no standalone word article is selected.")
    assert row["reason"] != old_reason and expected == after
    assert json.loads((files / "b185-binding-audit.txt").read_bytes())["manifestFresh"]
    payload = (root / ledger_path).read_bytes()
    git("diff", "--check")
    git("add", "--", ledger_path)
    assert git("show", ":" + ledger_path) == payload
    env = {**os.environ,
           "GIT_AUTHOR_NAME": "Roman Konstantinovskiy", "GIT_AUTHOR_EMAIL": "stop-cran@list.ru",
           "GIT_COMMITTER_NAME": "Roman Konstantinovskiy", "GIT_COMMITTER_EMAIL": "stop-cran@list.ru"}
    subprocess.run([
        "git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false",
        "-c", "user.signingkey=D4C9A275A218AF747B787AFA9D94B9D311BD26A7",
        "commit", "-S", "-m", "Remove stale standalone-word reference from B185 source record",
        "-m", "Only the source-only Ryou disposition changes. Learner files, selector inputs and the manifest remain byte-for-byte identical to the reviewed candidate.",
        "-m", "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>",
    ], check=True, env=env)
    head = git("rev-parse", "HEAD").decode().strip()
    assert not git("status", "--porcelain").strip()
    assert git("diff", "--name-only", learner, head).decode().splitlines() == [ledger_path]
    assert git("show", head + ":" + ledger_path) == payload
    signature = git("log", "-1", "--format=%G?%n%GK").decode().splitlines()
    assert signature[0] in ("G", "U") and signature[1] == "9D94B9D311BD26A7"
    record = {
        "learnerReviewedSnapshot": learner, "sourceRecordSnapshot": head,
        "changedPaths": [ledger_path], "ledgerSha256": sha(payload),
        "beforeReason": old_reason, "afterReason": row["reason"],
        "runtimeAndManifestGitDiff": [],
        "limits": "Signed local source-record correction only; final consistency confirmation and publication remain pending.",
    }
    save(files / "b185-binding-freeze.json", record)
    print(json.dumps(record, ensure_ascii=False))


def pack():
    freeze_record = json.loads((files / "b185-binding-freeze.json").read_bytes())
    head = git("rev-parse", "HEAD").decode().strip()
    assert head == freeze_record["sourceRecordSnapshot"]
    assert not git("status", "--porcelain").strip()
    assert not list(packet.glob("binding-*"))
    assert git("diff", "--name-only", learner, head).decode().splitlines() == [ledger_path]
    old_manifest = git("show", learner + ":manifest.json")
    manifest_bytes = git("show", head + ":manifest.json")
    assert old_manifest == manifest_bytes
    manifest = json.loads(manifest_bytes)
    earlier = json.loads((packet / "confirm-selector-binding.json").read_bytes())
    rows = []
    for path, digest in earlier["runtimePaths"].items():
        old = git("show", learner + ":" + path)
        raw = git("show", head + ":" + path)
        assert raw == old and sha(raw) == digest
        canonical = sha(raw.replace(b"\r\n", b"\n"))
        assert canonical == manifest["files"][path]
        rows.append({"article": path, "rawGitBlobSha256": digest,
                     "canonicalManifestSha256": canonical, "crlfPairs": raw.count(b"\r\n")})
    differences = [row for row in rows
                   if row["rawGitBlobSha256"] != row["canonicalManifestSha256"]]
    assert {row["article"] for row in differences} == {
        "kanji/名.md", "kanji/土.md", "kanji/自.md", "words/ねばねば.md"}
    assert len(rows) == 50
    fresh_manifest = json.loads((files / f"b185-manifest-{head[:12]}.json").read_bytes())
    assert fresh_manifest["snapshot"] == head and not fresh_manifest["missingOrMismatchedRuntimePaths"]
    assert fresh_manifest["manifestSha256"] == sha(manifest_bytes)
    assert fresh_manifest["verifiedRuntimeHashes"] == 10687
    record = {
        **freeze_record,
        "originalBindingSha256": sha((packet / "confirm-selector-binding.json").read_bytes()),
        "manifestSha256BeforeAndAfter": sha(manifest_bytes),
        "contentVersionBeforeAndAfter": manifest["contentVersion"],
        "allArticleBindingsVerified": len(rows),
        "normalizationDifferences": differences,
        "explanation": "The original runtimePaths values are SHA-256 of exact Git blob bytes. The manifest hashes textual content after CRLF-to-LF normalization, per tools/build_manifest.py:18-19. Four inherited CRLF files therefore have two correct but different digests. Both representations now have explicit names. No file was normalized or silently replaced.",
        "freshCommittedManifestVerification": fresh_manifest,
        "carriedSelectorProofs": {
            name: sha((files / name).read_bytes()) for name in (
                "b185-word-reading-proof.json", "b185-meaning-regressions.json",
                "b185-meaning-delta.json", "b185-kanji-meaning-proof.json",
                "b185-reverse-kanji.json", "b185-meaning-label-dossier.json",
                f"b185-reading-regressions-{learner[:12]}-{manifest['contentVersion']}.json")
        },
        "limits": "All repository paths except the single source-record field are unchanged. Selector checks remain executions against the learner snapshot, carried forward by exact runtime/manifest equality, not relabeled fresh runs. Current committed manifest and deterministic packages were separately verified. No native or device claim.",
    }
    save(files / "b185-binding-evidence.json", record)
    chunks(packet, "binding-evidence", json.dumps(record, ensure_ascii=False, indent=1).splitlines())
    chunks(packet, "binding-hashes", [json.dumps(row, ensure_ascii=False) for row in rows])
    diff = git("diff", "--unified=5", learner, head, "--", ledger_path).decode()
    (packet / "binding-ledger-diff.txt").write_text(diff, "utf-8", newline="\n")
    current = json.loads(git("show", head + ":" + ledger_path))
    save(packet / "binding-dragon-dispositions.json",
         [row for row in current["readingDispositions"] if row["kanji"] == "竜"])
    code = git("show", head + ":tools/build_manifest.py").decode().splitlines()
    excerpt = "Exact committed tools/build_manifest.py lines 18-28:\n" + "\n".join(
        f"{i + 1}: {code[i]}" for i in range(17, 28)) + "\n"
    (packet / "binding-hash-implementation.txt").write_text(excerpt, "utf-8", newline="\n")
    for source, name in (
        (files / "b185-binding-audit.txt", "binding-audit.txt"),
        (files / f"b185-package-check-{head[:12]}.txt", "binding-package-check.txt"),
    ):
        (packet / name).write_bytes(source.read_bytes())
    inventory = {path.name: {"bytes": path.stat().st_size, "sha256": sha(path.read_bytes())}
                 for path in sorted(packet.glob("binding-*"))}
    assert all(row["bytes"] < 20000 for row in inventory.values())
    save(packet / "binding-inventory.json", {"snapshot": head, "files": inventory})
    prompt = (
        f"Original consistency reviewer, narrow B185 evidence correction at {head}, "
        f"compared with your reviewed learner snapshot {learner}. The approved directory is {packet}. "
        "Use ONLY ONE view call per response, serially, with these absolute paths. "
        "Reconcile your two remaining findings: the stale source-only リョウ reference and the four "
        "raw/canonical digest discrepancies. Read every listed file fully. The only repository change is "
        "one source-record reason; all learner files and manifest bytes are identical. The new evidence "
        "recomputes all 50 raw Git and canonical manifest hashes, shows the exact CRLF normalization "
        "implementation, and verifies the new committed manifest and deterministic packages. "
        "Original proofs/packet remain unmodified. Selector runs retain their actual learner snapshot; "
        "they carry forward by equality, not as fresh execution. No new learner-content review or repeated "
        "full 79-file pass is requested. Reassess the exact two claims; preserve other bounded findings, "
        "optional suggestions and limits. Use CLEAN/NEEDS FIX/UNVERIFIED verdicts separately for consistency, "
        "bounded quiz safety and scoped coverage. Report resolved/withdrawn/unresolved dispositions, "
        "without native, phone, publication or arbitrary-pool claims. No edits, commands, delegation, "
        "external access, unrelated directories or other reviewers' reports.\n"
        + "\n".join(str(packet / name) for name in inventory)
    )
    (packet / "gpt-binding-task.txt").write_text(prompt + "\n", "utf-8", newline="\n")
    (runs / "binding-snapshot").write_text(head + "\n", "ascii")
    print(json.dumps({"snapshot": head, "learnerSnapshot": learner,
                      "payloads": len(inventory), "allHashesVerified": len(rows),
                      "normalizationDifferences": len(differences)}))


if __name__ == "__main__":
    {"freeze": freeze, "packet": pack}[sys.argv[1]]()
