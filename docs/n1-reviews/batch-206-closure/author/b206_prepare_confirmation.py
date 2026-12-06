"""Freeze the three narrow review fixes and their real native/render evidence."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
OLD = "27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e"
NEW = "b53d172f397de43874395f39146358922d5bb5d0"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
blob = lambda revision, name: subprocess.check_output(["git", "show", revision + ":" + name])
body = lambda raw: raw.decode("utf-8-sig").replace("\r\n", "\n").split("---", 2)[2].strip()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == NEW
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
old_manifest, manifest = (json.loads(blob(revision, "manifest.json")) for revision in (OLD, NEW))
assert manifest["contentVersion"] == "6a780488f52bc7e8"
assert old_manifest["files"].keys() == manifest["files"].keys()
assert {k: v for k, v in old_manifest.items() if k not in ("files", "contentVersion")} == {
    k: v for k, v in manifest.items() if k not in ("files", "contentVersion")}
assert sum(name.startswith("kanji/") for name in manifest["files"]) == 2050
assert sum(name.startswith("words/") for name in manifest["files"]) == 5812
changed = sorted(name for name, digest in manifest["files"].items()
                 if digest != old_manifest["files"][name])
assert changed == ["kanji/孟.md", "kanji/春.md", "words/宏壮.md"]

if sys.argv[1] == "render":
    preview = F / "b206-review-v1-preview"
    preview.mkdir(exist_ok=False)
    previous = F / "b206-author-v3-preview"
    original = load(previous / "inventory.json")
    carried = []
    for index, row in enumerate(original["articles"]):
        name = row["article"]
        raw = ROOT.joinpath(*name.split("/")).read_bytes()
        assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
        if body(raw) == body(blob(OLD, name)):
            cached = previous / f"{index:02d}-{row['rawSha256'][:12]}.gfm.html"
            assert sha(cached.read_bytes()) == row["gfmSha256"]
            (preview / f"{index:02d}-{sha(raw)[:12]}.gfm.html").write_bytes(cached.read_bytes())
            carried.append(name)
    assert len(carried) == 10
    script = (F / "b206-author-v3-preview-effective.py").read_text("utf-8")
    assert script.count('out = files / "b206-author-v3-preview"') == 1
    script = script.replace('out = files / "b206-author-v3-preview"',
                            'out = files / "b206-review-v1-preview"')
    preview_script = F / "b206-review-v1-preview-effective.py"
    assert not preview_script.exists()
    preview_script.write_text(script, "utf-8", newline="\n")
    subprocess.run([sys.executable, "-B", "-X", "utf8", str(preview_script)], check=True)
    capture = (F / "b206-author-v3-capture-effective.py").read_text("utf-8")
    capture = capture.replace("b206-author-v3-preview", "b206-review-v1-preview")
    capture = capture.replace("b206-author-v3-render", "b206-review-v1-render")
    marker = '        for i, article in enumerate(inventory["articles"]):\n'
    assert capture.count(marker) == 1
    capture = capture.replace(marker, marker +
                              '            if article["article"] not in {"kanji/孟.md", "kanji/春.md"}:\n'
                              '                continue\n')
    capture = capture.replace('"articles": len(inventory["articles"])',
                              '"articles": len({row["article"] for row in rows})')
    capture_script = F / "b206-review-v1-capture-effective.py"
    assert not capture_script.exists()
    capture_script.write_text(capture, "utf-8", newline="\n")
    subprocess.run([sys.executable, "-B", "-X", "utf8", str(capture_script)], check=True)
    evidence = {
        "snapshot": NEW, "initialSnapshot": OLD, "contentVersion": manifest["contentVersion"],
        "unchangedBodiesWithCarriedGfm": carried,
        "freshGfmAndCaptures": ["kanji/孟.md", "kanji/春.md"],
        "previewScriptSha256": sha(preview_script.read_bytes()),
        "captureScriptSha256": sha(capture_script.read_bytes()),
        "limits": "Ten HTML body renderings are carried by exact normalized body equality. Only two changed articles have fresh desktop/mobile and right-table captures. No fresh native Android/device rendering.",
    }
    (F / "b206-review-render-binding.json").write_text(
        json.dumps(evidence, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
elif sys.argv[1] == "packet":
    out = F / ("b206-confirm-" + NEW[:12])
    assert not out.exists()
    records = {}

    def add(name, raw):
        assert name not in records
        records[name] = raw if isinstance(raw, bytes) else raw.encode("utf-8")

    add("snapshot.txt", f"""B206 bounded confirmation, not a new blind initial review
Initial reviewed snapshot: {OLD}
Corrected signed local snapshot: {NEW}
Accepted base: 12d2748770667f2a39a975d090d441b1b11e4733
Selection base: 20e595c19eafc868c33585278e17019ec2756234
Content version: {manifest["contentVersion"]}
Publication: none; accepted accounting remains 1055/1228, 173 absent.
Scope: one direct word-Meaning guard and four seasonal/historical usage cues.
No titles, readings, levels, selected readings, membership, strokes or support mappings changed.
The initial reports and their original 22-pair tests remain unchanged historical evidence.
Current native word tests were executed on dirty initial HEAD before this signed checkpoint.
Their 5812 manifest-bound word hashes equal the corrected signed snapshot exactly.
All 2050 kanji front-matter blocks are unchanged; earlier kanji selector execution is carried, not rerun.
Changed-file bodies and the actual diff are supplied in full.
Independent initial reviews are already complete; this is a bounded regression confirmation.
Each reviewer retains only their own assigned facet plus separate scoped coverage.
Use one direct call per response, no nested agents, no edits, and preserve evidence limits.
""")
    diff = subprocess.check_output(["git", "-c", "core.quotepath=false", "diff",
                                    OLD, NEW, "--", *changed])
    add("learner.diff", diff)
    texts = []
    for name in changed + ["words/孟春.md"]:
        raw = blob(NEW, name)
        texts.append(f"FILE {name}; SHA256 {sha(raw)}\n" +
                     "\n".join(f"L{i}:{line}" for i, line in enumerate(raw.decode().splitlines(), 1)))
    add("articles-01.txt", "\n\n".join(texts) + "\n")
    add("additional-jmdict-1476060.xml", (F / "b206-bakudai-jmdict.xml").read_bytes())
    add("literal-word-cases.json", (F / "b206-word-cases-review.json").read_bytes())
    for label in ("meaning-red-c2-1", "meaning-green-c2-1", "reading-green-c2-1"):
        folder = F / "b206-native-words-review" / label
        report = load(folder / "report.json")
        if "green" in label:
            assert report["contentVersion"] == manifest["contentVersion"]
            assert report["allWordHashes"] == {name: digest for name, digest in manifest["files"].items()
                                               if name.startswith("words/") and name.endswith(".md")}
        report.pop("allWordHashes")
        add(label + "-report.json", json.dumps(report, ensure_ascii=False, indent=2) + "\n")
        lines = (folder / "stdout.tsv").read_text("utf-8").splitlines()
        selected = []
        for line in lines:
            fields = line.split("\t")
            if fields[0] == "partial" and set(fields[1:3]) == {"宏壮", "莫大"}:
                selected.append("\t".join(fields[:9]))
            elif fields[0] == "full" and fields[1] in {"宏壮", "莫大"}:
                selected.append("\t".join(fields[:6]))
            elif fields[0] in {"result", "sensitivity"} or fields[0] == "reading":
                selected.append(line)
        add(label + "-extract.tsv", "\n".join(selected) + "\n")
    rows = []
    for name in changed:
        before, after = blob(OLD, name), blob(NEW, name)
        same_header = before.split(b"---", 2)[1] == after.split(b"---", 2)[1]
        same_body = body(before) == body(after)
        assert same_header == name.startswith("kanji/")
        assert same_body == name.startswith("words/")
        rows.append({"article": name, "beforeSha256": sha(before), "afterSha256": sha(after),
                     "frontMatterByteEqual": same_header, "normalizedBodyEqual": same_body})
    add("revision-bindings.json", json.dumps({
        "initialSnapshot": OLD, "snapshot": NEW, "manifestSha256": sha(blob(NEW, "manifest.json")),
        "coreManifestFiles": len(manifest["files"]), "changed": rows,
        "all2050KanjiHeadersUnchanged": True, "all5812WordBodiesUnchanged": True,
        "limits": "Header/body equality binds carried results; it is not a new execution or fresh linguistic review."
    }, ensure_ascii=False, indent=2) + "\n")
    captures = load(F / "b206-review-v1-render" / "results.json")
    add("fresh-render-captures.json", json.dumps(captures, ensure_ascii=False, indent=2) + "\n")
    add("render-binding.json", (F / "b206-review-render-binding.json").read_bytes())
    assert all(len(raw) <= 16500 for raw in records.values())
    out.mkdir()
    inventory = {}
    for name, raw in records.items():
        (out / name).write_bytes(raw)
        inventory[name] = {"sha256": sha(raw), "bytes": len(raw), "lines": len(raw.decode().splitlines())}
    (out / "inventory.json").write_text(json.dumps(inventory, indent=2) + "\n", "utf-8", newline="\n")
    print(json.dumps({"snapshot": NEW, "files": len(records), "packet": str(out)}))
else:
    raise ValueError(sys.argv[1])
