"""Re-root B202's ledger inside the upstream heading merge, preserving author content."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import subprocess

root, files = Path.cwd(), Path(__file__).parent
folder = root / "docs" / "n1-sources"
old = "301651e1f6b8dc9adce43fab0da206a3ec9a9089"
parent = "f83429b5d8cb073f2018066b0980d522ba32b20d"
upstream = "8c9644c276fef74938f5bfc3c056181ee19c94db"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-c", "core.quotepath=false", *args])


def blob(ref, name):
    return git("show", f"{ref}:{name}")


def normalized(name):
    return root.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")


assert git("rev-parse", "HEAD").decode().strip() == parent
assert git("rev-parse", "MERGE_HEAD").decode().strip() == upstream
assert git("diff", "--name-only", "--diff-filter=U").decode().splitlines() == ["manifest.json"]
ledger_path = folder / "batch-202-progress.json"
membership_path = folder / "batch-202-membership.json"
ledger = json.loads(ledger_path.read_bytes())
membership = json.loads(membership_path.read_bytes())
assert ledger["baseCommit"] == membership["baseCommit"] == old
assert ledger["selectionBase"] == membership["selectionBase"] == old
assert not ledger["published"] and not ledger["runtimePublished"]
for name in ("source-index.json", "baseline-word-candidates.json"):
    repo_name = "docs/n1-sources/" + name
    expected = blob(upstream, repo_name).replace(b"\r\n", b"\n")
    assert normalized(repo_name) == expected
    assert blob(old, repo_name).replace(b"\r\n", b"\n") == expected

owned = {row["article"] for row in ledger["supportMappings"]}
owned |= {row["article"] for row in ledger["changedReusedPassages"]}
owned |= {f"{kind}/{char}.{suffix}" for char in ledger["membership"]
          for kind, suffix in (("kanji", "md"), ("strokes", "json"))}
assert len(owned) == 28
for name in sorted(owned - {"words/また.md"}):
    assert normalized(name) == blob(parent, name).replace(b"\r\n", b"\n"), name
incoming = blob(upstream, "words/また.md").decode("utf-8").replace("\r\n", "\n")
expected = incoming
for row in ledger["changedReusedPassages"]:
    if row["article"] == "words/また.md":
        assert expected.count(row["before"]) == 1
        expected = expected.replace(row["before"], row["after"], 1)
assert normalized("words/また.md").decode("utf-8") == expected
upstream_manifest = json.loads(blob(upstream, "manifest.json"))
source = json.loads((folder / "source-index.json").read_bytes())
pending = [row for row in source if row["statusAtFreeze"] == "pending"]
present = [row for row in pending if row["article"] in upstream_manifest["files"]]
absent = [row for row in pending if row["article"] not in upstream_manifest["files"]]
assert len(present) == 1033 and len(absent) == 195
assert all(int(row["metadata"]["grade"]) == 9 for row in absent)
assert [row["kanji"] for row in absent[:5]] == ledger["membership"]

out = files / "b202-integration-8c9644c2"
out.mkdir(exist_ok=False)
(out / "premerge-ledger.json").write_bytes(ledger_path.read_bytes())
(out / "premerge-membership.json").write_bytes(membership_path.read_bytes())
(out / "conflicted-manifest.json").write_bytes((root / "manifest.json").read_bytes())
reused_names = {row["article"] for row in ledger["changedReusedPassages"]}
for name in reused_names:
    base_raw = blob(upstream, name)
    old_text = base_raw.decode("utf-8").replace("\r\n", "\n")
    for row in ledger["changedReusedPassages"]:
        if row["article"] != name:
            continue
        assert old_text.count(row["before"]) == 1, name
        old_text = old_text.replace(row["before"], row["after"], 1)
        row["baseGitSha256"] = sha(base_raw)
        row["draftNormalizedSha256"] = sha(normalized(name))
    assert old_text.encode() == normalized(name), name
ledger["base"] = ledger["baseCommit"] = upstream
changed = git("diff", "--name-only", old, upstream).decode("utf-8").splitlines()
ledger["integration"] = {
    "recordedAt": datetime.now(timezone.utc).isoformat(),
    "merged": True, "upstream": upstream, "localParent": parent,
    "selectionBase": old, "upstreamChangedPaths": len(changed),
    "upstreamWordHeadings": sum(name.startswith("words/") for name in changed),
    "scope": "Incoming kana-heading normalization with its format/validator/tests/manifest. No new source membership or source/baseline-candidate changes.",
    "authorRuntimePreserved": sorted(owned - {"words/また.md"}),
    "combinedWordChange": {
        "article": "words/また.md",
        "rule": "Incoming complete article plus the exact existing B202 recognition-note replacement, without reverting the new H1.",
        "incomingGitSha256": sha(blob(upstream, "words/また.md")),
        "combinedNormalizedSha256": sha(normalized("words/また.md")),
    },
    "limits": "Unpublished author integration, not independent review or delivery acceptance; final combined checks remain separate.",
}
ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
membership_text = membership_path.read_text("utf-8")
needle = f'"baseCommit": "{old}"'
assert membership_text.count(needle) == 1
membership_path.write_text(membership_text.replace(needle, f'"baseCommit": "{upstream}"'),
                           "utf-8", newline="\n")
subprocess.run(["python", "-B", "-X", "utf8", "tools/build_manifest.py"], check=True)
print(json.dumps({
    "baseCommit": upstream, "selectionBase": old, "ownedRuntimePaths": len(owned),
    "upstreamWordHeadings": ledger["integration"]["upstreamWordHeadings"],
    "combinedWord": "また", "remainingAtBase": len(absent),
}, ensure_ascii=False))
