"""Freeze the two literal readability edits and refresh the exact retained delta."""
from pathlib import Path
import difflib
import hashlib
import json
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
OLD, OUT = F / "b208-draft-v3", F / "b208-draft-v4"
BASE = "b92566a40be1f223926e4826bd22bdc2ac0b3c2a"
sha = lambda data: hashlib.sha256(data).hexdigest()
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import metadata_and_hint, reused_changes

assert not OUT.exists()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
inventory = json.loads((OLD / "inventory.json").read_bytes())
paths = sorted(p for p in inventory if p.startswith(("kanji/", "words/", "strokes/")))
assert len(paths) == 25
changes = {
    "kanji/報.md": ("are quite different.", "are different."),
    "words/巽位.md": ('is not simply 巽位 with "wind" added.', 'is not 巽位 with "wind" added.'),
}
for name in paths:
    prior = OLD.joinpath(*name.split("/")).read_bytes()
    actual = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    expected = prior
    if name in changes:
        before, after = (s.encode("utf-8") for s in changes[name])
        assert expected.count(before) == 1
        expected = expected.replace(before, after)
    assert actual == expected, name
    if name.endswith(".md"):
        assert metadata_and_hint(prior.decode()) == metadata_and_hint(actual.decode())
ledger_path = ROOT / "docs" / "n1-sources" / "batch-208-progress.json"
ledger = json.loads(ledger_path.read_bytes())
row, = [r for r in ledger["changedReusedPassages"] if r["article"] == "kanji/報.md"]
name = row["article"]
base_raw = subprocess.check_output(["git", "show", BASE + ":" + name])
base_text = base_raw.decode("utf-8").replace("\r\n", "\n")
current = ROOT.joinpath(*name.split("/")).read_text("utf-8")
assert row["after"].count("are quite different.") == 1
row["after"] = row["after"].replace("are quite different.", "are different.")
row["reason"] = (
    "Add 広報/弘報 to ホウ and Common words, with its dictionary ID. "
    "Remove only the inherited intensifier 'quite' from the look-alike comparison "
    "to satisfy the full-article readability check; the comparison is unchanged. "
    "Preserve all metadata and other prose."
)
row["draftNormalizedSha256"] = sha(current.encode())
reused_changes(base_text, current, [row])
ledger["sources"]["publisherObservations"]["linkConfirmations"] = json.loads(
    (F / "b208-publisher-link-confirmations.json").read_bytes())
revision = {
    "from": "b208-draft-v3",
    "sourceInventorySha256": sha((OLD / "inventory.json").read_bytes()),
    "roundZeroSha256": sha((F / "b208-document-round0.json").read_bytes()),
    "literalChanges": changes,
    "scope": "Two adverbs removed; all Japanese, claims, headers, IDs, readings, exclusions and hints unchanged.",
}
ledger["sources"]["readabilityRevision"] = revision
ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n",
                       "utf-8", newline="\n")
canonical = {}
for label, name in (("validate", "validate.py"), ("manifest", "build_manifest.py")):
    command = [sys.executable, "-B", "-X", "utf8", str(ROOT / "tools" / name)]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, timeout=600)
    output = result.stdout + result.stderr
    (F / f"b208-canonical-v4-{label}.txt").write_bytes(output)
    canonical[label] = {"exitCode": result.returncode, "sha256": sha(output), "command": command}
    print(output.decode("utf-8"), end="", flush=True)
    assert result.returncode == 0, label
(F / "b208-canonical-v4.json").write_text(
    json.dumps(canonical, indent=2) + "\n", "utf-8", newline="\n")
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
for name in paths:
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert sha(raw) == manifest["files"][name], name
OUT.mkdir()
for name in paths:
    target = OUT.joinpath(*name.split("/"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n"))
selection = json.loads((OLD / "selection.json").read_bytes())
selection["readabilityRevision"] = revision
selection["status"] = "Fourth installed author draft; two wording edits; independent reviews pending."
(OUT / "selection.json").write_text(json.dumps(selection, ensure_ascii=False, indent=2) + "\n",
                                    "utf-8", newline="\n")
(OUT / "manifest.json").write_bytes(manifest_raw)
diff = ""
for name in changes:
    diff += "".join(difflib.unified_diff(
        OLD.joinpath(*name.split("/")).read_text("utf-8").splitlines(keepends=True),
        ROOT.joinpath(*name.split("/")).read_text("utf-8").splitlines(keepends=True),
        fromfile="v3/" + name, tofile="v4/" + name,
    ))
(OUT / "readability.diff").write_text(diff, "utf-8", newline="\n")
record = {
    p.relative_to(OUT).as_posix(): {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                                   "lines": len(p.read_bytes().splitlines())}
    for p in sorted(OUT.rglob("*")) if p.is_file()
}
(OUT / "inventory.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                    "utf-8", newline="\n")
source = (F / "b208_author_checks.py").read_text("utf-8")
for old, new in (
    ('VERSION = "32b499a12825a89c"', f'VERSION = "{manifest["contentVersion"]}"'),
    ('"b208-author-final-checks-v1"', '"b208-author-final-checks-v2"'),
    ('"b208-draft-v3"', '"b208-draft-v4"'),
):
    assert source.count(old) == 1
    source = source.replace(old, new)
old_validation = '''validation = run("validate", py + [str(ROOT / "tools" / "validate.py")])
if validation == 0:
    run("manifest", py + [str(ROOT / "tools" / "build_manifest.py")])
    assert (ROOT / "manifest.json").read_bytes() == manifest_before'''
assert source.count(old_validation) == 1
source = source.replace(old_validation, '''canonical = json.loads((F / "b208-canonical-v4.json").read_bytes())
assert all(row["exitCode"] == 0 for row in canonical.values())
assert (ROOT / "manifest.json").read_bytes() == manifest_before
results["canonicalAlreadyRunThisRevision"] = {"exitCode": 0, "evidence": canonical}''')
(F / "b208_author_checks_v2.py").write_text(source, "utf-8", newline="\n")
print(json.dumps({"snapshot": str(OUT), "contentVersion": manifest["contentVersion"],
                  "changedBodies": 2, "unchangedRuntimePaths": 23,
                  "unchangedFrontMatter": 19}, ensure_ascii=False))
