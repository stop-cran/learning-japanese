"""Verify the integrated runtime and exact parent preservation before signing."""
from pathlib import Path
import hashlib
import json
import subprocess

ROOT, F = Path.cwd(), Path(__file__).parent
OURS = "cb74a3ef52c91640d106fcfb40bf91375dba372e"
UPSTREAM = "1fe8f3b5f6728febec851b7ea5b4ea8ce3ddd359"
SELECTION = "5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", *args])


def blob(ref, name):
    oid = git("rev-parse", f"{ref}:{name}").decode().strip()
    return git("cat-file", "blob", oid)


assert git("rev-parse", "HEAD").decode().strip() == OURS
assert git("rev-parse", "MERGE_HEAD").decode().strip() == UPSTREAM
ledger = json.loads((ROOT / "docs" / "n1-sources" / "batch-210-progress.json").read_bytes())
member = json.loads((ROOT / "docs" / "n1-sources" / "batch-210-membership.json").read_bytes())
assert ledger["baseCommit"] == member["baseCommit"] == UPSTREAM
assert ledger["selectionBase"] == member["selectionBase"] == SELECTION
raw = (ROOT / "manifest.json").read_bytes()
current = json.loads(raw)
our = json.loads(blob(OURS, "manifest.json"))
up = json.loads(blob(UPSTREAM, "manifest.json"))
bindings = {}
for name in ("kanji/使.md", "kanji/用.md",
             "docs/n1-sources/source-index.json", "docs/n1-sources/baseline-word-candidates.json"):
    expected = blob(UPSTREAM, name)
    actual = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert actual == expected.replace(b"\r\n", b"\n"), name
    bindings[name] = sha(expected)
for section, values in our.items():
    if not isinstance(values, dict):
        continue
    assert values.keys() == current[section].keys()
    for name, digest in values.items():
        expected = up[section][name] if name in ("kanji/使.md", "kanji/用.md") else digest
        assert current[section][name] == expected, name
for section, values in current.items():
    if isinstance(values, dict):
        for name, digest in values.items():
            contents = ROOT.joinpath(*name.split("/")).read_bytes()
            if name.endswith((".md", ".json")):
                contents = contents.replace(b"\r\n", b"\n")
            assert sha(contents) == digest, name
old = {(s, n): d for s, values in up.items() if isinstance(values, dict) for n, d in values.items()}
now = {(s, n): d for s, values in current.items() if isinstance(values, dict) for n, d in values.items()}
added = sorted(now.keys() - old.keys())
changed = sorted(k for k in old.keys() & now.keys() if old[k] != now[k])
removed = old.keys() - now.keys()
assert len(added) == 16 and len(changed) == 10 and not removed
deep = "docs/n1-reviews/batch-158-closure/confirm-packet/c3gpt/evidence/integrity/app-code/core/src/main/kotlin/io/github/stopcran/kanji/core/content/KanjiMeaningMetadata.kt"
deep_raw = Path("\\\\?\\" + str(ROOT.joinpath(*deep.split("/")))).read_bytes()
assert deep_raw == blob(OURS, deep) == blob(UPSTREAM, deep)
record = {
    "preMergeHead": OURS, "upstream": UPSTREAM, "selectionBase": SELECTION,
    "manifestSha256": sha(raw), "contentVersion": current["contentVersion"],
    "runtimeDelta": {"added": added, "changed": changed, "removed": []},
    "upstreamBindings": bindings, "allOtherPreMergeRuntimeHashesPreserved": True,
    "allCurrentRuntimeHashesMatchDisk": True,
    "deepPathWarning": {
        "path": deep, "sha256": sha(deep_raw), "bytes": len(deep_raw),
        "resolution": "The unmodified CRLF evidence blob matches both parents byte for byte. Use core.longpaths=true for Git and object-ID cat-file reads. The earlier hash-object check with a backslash path applied normalization; it was not a content change.",
    },
    "boundary": "Integrated draft preservation only; independent acceptance, public CI, served downloads and publication remain pending.",
}
out = F / "b210-integration-draft-receipt.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"contentVersion": current["contentVersion"], "added": len(added),
                  "changed": len(changed), "removed": 0, "preservedUpstream": list(bindings)}, ensure_ascii=False))
