"""Check and seal the two review-driven B207 prose corrections."""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
INITIAL = "832e38bf973109d7bbac23b803214bafc272ffe8"
CHANGED = {"kanji/嵩.md", "words/巌壁.md"}
OUT = F / "b207-correction-checks-v1"
PY = [sys.executable, "-B", "-X", "utf8"]
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(path, data):
    assert not path.exists(), path
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


def run(name, command):
    path = OUT / (name + ".txt")
    assert not path.exists(), path
    result = subprocess.run(command, cwd=ROOT, capture_output=True)
    path.write_bytes(result.stdout + result.stderr)
    save(OUT / (name + ".json"), {
        "command": command, "exitCode": result.returncode,
        "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr),
        "combinedOutputSha256": sha(path.read_bytes()),
    })
    print(name + ": exit=" + str(result.returncode), flush=True)
    print("\n".join(path.read_text("utf-8").splitlines()[-8:]), flush=True)
    assert result.returncode == 0, name


def effective(before, after, changes):
    target = F / after
    assert not target.exists(), target
    source = (F / before).read_text("utf-8")
    for old, new in changes:
        assert old in source, (before, old)
        source = source.replace(old, new)
    compile(source, str(target), "exec")
    target.write_text(source, "utf-8", newline="\n")
    return target


assert sys.argv[1:] in (["validate"], ["native"], ["render"])
assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT).decode().strip() == INITIAL
phase = sys.argv[1]
if phase == "validate":
    OUT.mkdir(exist_ok=False)
    run("validate", PY + [str(ROOT / "tools" / "validate.py")])
    run("manifest", PY + [str(ROOT / "tools" / "build_manifest.py")])
    run("audit", PY + [str(ROOT / "tools" / "audit_n1_batch.py"), "--batch", "207"])
    old = json.loads((F / "b207-draft-v4" / "manifest.json").read_bytes())
    current_raw = (ROOT / "manifest.json").read_bytes()
    current = json.loads(current_raw)
    assert set(old["files"]) == set(current["files"])
    assert {n for n in current["files"] if old["files"][n] != current["files"][n]} == CHANGED
    for key in current:
        if key not in ("files", "contentVersion"):
            assert current[key] == old[key], key
    for name in CHANGED:
        before = (F / "b207-draft-v4").joinpath(*name.split("/")).read_text("utf-8")
        after = ROOT.joinpath(*name.split("/")).read_text("utf-8")
        assert before.split("---", 2)[1] == after.split("---", 2)[1], name
    diff = subprocess.check_output([
        "git", "--no-pager", "-c", "core.quotepath=false", "diff",
        "--ignore-cr-at-eol", INITIAL, "--", *sorted(CHANGED)], cwd=ROOT)
    (OUT / "learner.diff").write_bytes(diff)
    snapshot = F / "b207-draft-v5"
    snapshot.mkdir(exist_ok=False)
    inventory = json.loads((F / "b207-draft-v4" / "inventory.json").read_bytes())
    for name in inventory:
        target = snapshot.joinpath(*name.split("/"))
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n"))
    save(snapshot / "inventory.json", {
        p.relative_to(snapshot).as_posix(): {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size}
        for p in sorted(snapshot.rglob("*")) if p.is_file()
    })
    save(OUT / "binding.json", {
        "initialSnapshot": INITIAL, "uncommittedChangesIncluded": True,
        "contentVersion": current["contentVersion"], "manifestSha256": sha(current_raw),
        "changedRuntimeFiles": sorted(CHANGED), "frontMatterUnchanged": True,
        "learnerDiffSha256": sha(diff),
        "limits": "Fresh canonical validation and exact delta binding, not linguistic review or publication.",
    })
elif phase == "native":
    assert (OUT / "binding.json").is_file()
    for kind in ("kanji", "words"):
        version = "v2" if kind == "kanji" else "v3"
        for mode in ("reading", "meaning"):
            run(f"native-{kind}-{mode}", PY + [
                str(F / f"b207_native_{kind}_{version}.py"), mode, "review-v1"])
    type_script = effective("b207_type_cues_v2.py", "b207-review-v1-type-effective.py", [
        ('"b207-native-type-v2"', '"b207-native-type-review-v1"')])
    run("native-type", PY + [str(type_script)])
else:
    assert (OUT / "binding.json").is_file()
    preview = F / "b207-review-v1-preview"
    preview.mkdir(exist_ok=False)
    for path in (F / "b207-author-v3-preview").glob("*.gfm.html"):
        shutil.copyfile(path, preview / path.name)
    for path in (F / "b207-author-final-preview").glob("*.gfm.html"):
        shutil.copyfile(path, preview / path.name)
    render_script = effective(
        "b207-author-v3-preview-effective.py", "b207-review-v1-preview-effective.py",
        [("b207-author-v3-preview", "b207-review-v1-preview")])
    run("preview", PY + [str(render_script)])
    full = json.loads((preview / "inventory.json").read_bytes())
    (preview / "inventory.json").rename(preview / "all-pages.json")
    partial = {**full, "articles": [r for r in full["articles"] if r["article"] in CHANGED],
               "scope": "Two changed articles captured; other local navigation pages are rendered but not recaptured."}
    assert len(partial["articles"]) == 2
    save(preview / "inventory.json", partial)
    capture_script = effective(
        "b207-author-v3-capture-effective.py", "b207-review-v1-capture-effective.py",
        [("b207-author-v3-preview", "b207-review-v1-preview"),
         ("b207-author-v3-render", "b207-review-v1-render")])
    run("capture", PY + [str(capture_script)])
