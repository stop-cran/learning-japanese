"""Bind the narrow 俊彦 Type-cue correction and preserve the uncued native witness."""
from pathlib import Path
import hashlib
import json
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
OLD, OUT = F / "b208-draft-v2", F / "b208-draft-v3"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(path, value):
    assert not path.exists()
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


assert not OUT.exists()
selection = json.loads((OLD / "selection.json").read_bytes())
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == selection["baseCommit"]
inventory = json.loads((OLD / "inventory.json").read_bytes())
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
paths = sorted(name for name in inventory if name.startswith(("kanji/", "words/", "strokes/")))
assert len(paths) == 25
for name in paths:
    prior = OLD.joinpath(*name.split("/")).read_bytes()
    actual = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert sha(prior) == inventory[name]["sha256"]
    assert sha(actual) == manifest["files"][name]
    expected = prior
    if name == "words/俊彦.md":
        marker = b"tags: [kango, noun, literary, rare, people]\n"
        assert prior.count(marker) == 1 and b"typing_hint:" not in prior
        expected = prior.replace(marker, marker + "typing_hint: End with 彦\n".encode())
    assert actual == expected, name
old_type = json.loads((F / "b208-native-type-v2" / "installed.json").read_bytes())
case, = [r for r in old_type["cases"] if r["head"] == "俊彦" and r["typed"] == "俊足"]
assert case["verdict"] == "Wrong" and case["matched"] == "俊足" and case["hint"] is None
selection["typingHints"]["words/俊彦.md"] = [["typing_hint", "End with 彦", False]]
selection["typeCueRevision"] = {
    "from": "b208-draft-v2",
    "sourceInventorySha256": sha((OLD / "inventory.json").read_bytes()),
    "nativeRecordSha256": sha((F / "b208-native-type-v2" / "installed.json").read_bytes()),
    "uncuedCase": case,
    "reason": "The article explicitly recognizes 俊足's gifted-person sense. A Type-only ending cue narrows the requested spelling to 俊彦 instead of presenting the uncued English gloss as unique.",
    "change": "Add only typing_hint: End with 彦; do not alter grading, accepted spellings, lexical identity, readings or article prose.",
    "limits": "This cue does not claim exhaustive prompt uniqueness or that the alternate noun is linguistically wrong.",
}
selection["status"] = "Third installed author draft; native confirmation and independent reviews pending."
OUT.mkdir()
for name in paths:
    target = OUT.joinpath(*name.split("/"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n"))
save(OUT / "selection.json", selection)
(OUT / "manifest.json").write_bytes(manifest_raw)
save(OUT / "inventory.json", {
    p.relative_to(OUT).as_posix(): {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                                   "lines": len(p.read_bytes().splitlines())}
    for p in sorted(OUT.rglob("*")) if p.is_file()
})
source = (F / "b208_type_cues_v2.py").read_text("utf-8")
changes = {
    '"b208-native-type-v2"': '"b208-native-type-v3"',
    'targets = {"巴": "One kanji", "庄屋": "Start with 庄", "広報": "Start with 広",':
        'targets = {"巴": "One kanji", "庄屋": "Start with 庄", "広報": "Start with 広", "俊彦": "End with 彦",',
    "removes only four installed hints": "removes only five installed hints",
    "four actual Type-only hints": "five actual Type-only hints",
}
for old, new in changes.items():
    assert source.count(old) == 1, (old, source.count(old))
    source = source.replace(old, new)
script = F / "b208_type_cues_v3.py"
assert not script.exists()
script.write_text(source, "utf-8", newline="\n")
print(json.dumps({"snapshot": str(OUT), "contentVersion": manifest["contentVersion"],
                  "changedRuntimeFiles": 1, "changedBodyTexts": 0, "typeHints": 5}))
