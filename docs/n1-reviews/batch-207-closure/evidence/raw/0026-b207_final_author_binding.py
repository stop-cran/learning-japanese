"""Bind the one-word prose cleanup without pretending to rerun identical native inputs."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
BEFORE = F / "b207-draft-v3"
OUT = F / "b207-final-author-binding"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
sys.path.insert(0, str(ROOT / "tools"))
from build_manifest import build_manifest


def save(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


assert not OUT.exists()
old = json.loads((BEFORE / "manifest.json").read_bytes())
manifest_raw = (ROOT / "manifest.json").read_bytes()
current = json.loads(manifest_raw)
assert set(old["files"]) == set(current["files"])
changed = [name for name in current["files"] if old["files"][name] != current["files"][name]]
assert changed == ["kanji/嶺.md"], changed
for field in current:
    if field not in ("contentVersion", "files"):
        assert current[field] == old[field], field
before = (BEFORE / "kanji" / "嶺.md").read_text("utf-8")
after = (ROOT / "kanji" / "嶺.md").read_text("utf-8")
assert before.count("not simply [見]") == 1
assert before.replace("not simply [見]", "not [見]") == after
assert before.split("---", 2)[1] == after.split("---", 2)[1]
assert current == build_manifest(ROOT, publish_reading=True)
runtime_count = sum(len(rows) for rows in current.values() if isinstance(rows, dict))
assert runtime_count == 11339, runtime_count
OUT.mkdir()
lint = Path(r"C:\Users\romanko\AppData\Local\agency\plugins\sessions\agency-plugin-dYNBCCzNvCf0qdn8.p29100\root-1\ada-katana\lib\ada_readability.py")
run = subprocess.run([sys.executable, "-B", "-X", "utf8", str(lint), "lint",
                      "--file", str(ROOT / "kanji" / "嶺.md"), "--kind", "doc"],
                     capture_output=True, timeout=60)
(OUT / "嶺-lint.txt").write_bytes(run.stdout + run.stderr)
assert run.returncode == 0, (run.stdout + run.stderr).decode()
sources = [
    F / "b207-native-type-v2" / "report.json",
    F / "b207-native-kanji-v2" / "reading-final-author" / "report.json",
    F / "b207-native-kanji-v2" / "meaning-final-author" / "report.json",
    F / "b207-native-words-v3" / "reading-final-author" / "report.json",
    F / "b207-native-words-v3" / "meaning-final-author" / "report.json",
]
for path in sources:
    report = json.loads(path.read_bytes())
    assert report["contentVersion"] == old["contentVersion"], path
save(OUT / "binding.json", {
    "beforeContentVersion": old["contentVersion"], "currentContentVersion": current["contentVersion"],
    "currentManifestSha256": sha(manifest_raw), "changedRuntimeFiles": changed,
    "exactDelta": "Remove the English filler token simply from one kanji shape-comparison sentence.",
    "runtimeHashesFreshlyChecked": runtime_count,
    "everyWordByteUnchanged": True, "everyConsumedKanjiHeaderUnchanged": True,
    "nativeExecution": "Carried, not rerun after this body-only cleanup.",
    "nativeReports": {str(p.relative_to(F)): sha(p.read_bytes()) for p in sources},
    "renderBinding": "Sixteen source articles remain byte-identical after LF normalization; only kanji/嶺.md needs a fresh GFM render.",
    "lint": {"exitCode": run.returncode, "outputSha256": sha(run.stdout + run.stderr)},
    "limits": "Fresh byte/header binding is not a new native execution or a linguistic review. Native finite-pool and pre-existing-diagnostic limits remain unchanged.",
})
snapshot = F / "b207-draft-v4"
assert not snapshot.exists()
snapshot.mkdir()
inventory = json.loads((BEFORE / "inventory.json").read_bytes())
for name in inventory:
    path = snapshot.joinpath(*name.split("/"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((ROOT / name).read_bytes().replace(b"\r\n", b"\n"))
save(snapshot / "inventory.json", {
    p.relative_to(snapshot).as_posix(): {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size}
    for p in sorted(snapshot.rglob("*")) if p.is_file()
})
preview = F / "b207-author-final-preview"
assert not preview.exists()
preview.mkdir()
for path in (F / "b207-author-v3-preview").glob("*.html"):
    shutil.copyfile(path, preview / path.name)
source = (F / "b207-author-v3-preview-effective.py").read_text("utf-8")
source = source.replace("b207-author-v3-preview", "b207-author-final-preview")
needle = "for index, name in enumerate(paths):\n"
assert source.count(needle) == 1
source = source.replace(needle, needle + '    if name != "kanji/嶺.md":\n        continue\n')
effective = F / "b207-author-final-preview-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
print(json.dumps({"contentVersion": current["contentVersion"], "freshLint": True,
                  "nativeExecutionsCarried": len(sources), "freshRenderArticles": 1}))
