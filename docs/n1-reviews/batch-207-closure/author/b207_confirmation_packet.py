"""Freeze the corrected articles, actual diff and bounded confirmation evidence."""
import hashlib
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
INITIAL = "832e38bf973109d7bbac23b803214bafc272ffe8"
CURRENT = "f25e5cbbf4d61761a391f33ba0ed352b0312e817"
OUT = F / ("b207-confirmation-" + CURRENT[:12])
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.quotepath=false", "-c", "core.longpaths=true", *args], cwd=ROOT)
encode = lambda data: (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()
assert git("rev-parse", "HEAD").decode().strip() == CURRENT
assert not git("status", "--porcelain")
assert git("show", "-s", "--format=%G?%x00%GK%x00%ce", CURRENT).decode().strip() == (
    "G\0" + "9D94B9D311BD26A7\0stop-cran@list.ru")
changed = git("diff", "--name-only", INITIAL, CURRENT).decode().splitlines()
assert set(changed) == {"kanji/嵩.md", "words/巌壁.md", "manifest.json"}
manifest_raw = git("show", CURRENT + ":manifest.json")
manifest = json.loads(manifest_raw)
assert manifest_raw == (F / "b207-draft-v5" / "manifest.json").read_bytes()
assert manifest["contentVersion"] == "3a812523c47529f3"
inventory = load(F / "b207-draft-v5" / "inventory.json")
articles = sorted(n for n in inventory if n.endswith(".md"))
assert len(articles) == 17
bindings = []
for name in articles:
    before, after = git("show", INITIAL + ":" + name), git("show", CURRENT + ":" + name)
    assert sha(after) == inventory[name]["sha256"]
    assert sha(after.replace(b"\r\n", b"\n")) == manifest["files"][name]
    assert before.split(b"---", 2)[1] == after.split(b"---", 2)[1]
    bindings.append({"article": name, "beforeRawSha256": sha(before), "currentRawSha256": sha(after),
                     "unchanged": before == after, "frontMatterUnchanged": True})
assert sum(not r["unchanged"] for r in bindings) == 2
files = {
    "snapshot.txt": (
        f"B207 original-reviewer correction confirmation\nInitial: {INITIAL}\nCorrected: {CURRENT}\n"
        f"Content version: {manifest['contentVersion']}\nManifest SHA256: {sha(manifest_raw)}\n"
        "Unpublished signed correction; clean worktree. Two changed articles,15 byte-identical articles.\n"
        "Review the complete corrected articles and actual diff within your original facet, with scoped coverage separate.\n"
        "Other15 initial verdicts may be carried only within their original scopes; do not claim fresh full reads.\n"
    ).encode(),
    "corrected-articles.txt": b"\n\n".join(
        ("FILE " + name + "\n").encode() + git("show", CURRENT + ":" + name)
        for name in ("kanji/嵩.md", "words/巌壁.md")
    ),
    "learner.diff": git("diff", "--ignore-cr-at-eol", INITIAL, CURRENT, "--", "kanji", "words"),
    "article-bindings.json": encode(bindings),
    "writer-source-recheck.json": (F / "b207-writer-source-recheck.json").read_bytes(),
    "legacy-lint.txt": (F / "b207-gates-author-v3" / "lint.txt").read_bytes(),
    "readability-lint.txt": (F / "b207-final-author-binding" / "嶺-lint.txt").read_bytes(),
    "type-results.tsv": (F / "b207-native-type-review-v1" / "installed-stdout.tsv").read_bytes(),
    "canonical-validate.txt": (F / "b207-correction-checks-v1" / "validate.txt").read_bytes(),
    "canonical-audit.txt": (F / "b207-correction-checks-v1" / "audit.txt").read_bytes(),
}
families = "".join(p.read_text("utf-8") for p in sorted(
    (F / "b207-packet-832e38bf9731").glob("families-*.txt")))
entries = {}
for raw in re.findall(r"<entry>.*?</entry>", families, re.S):
    identity = ET.fromstring(raw).findtext("ent_seq")
    assert identity not in entries
    entries[identity] = raw
selected = ["1217050", "1839140", "1372880", "2016200", "2185610"]
files["relevant-families.txt"] = ("\n\n".join(entries[n] for n in selected) + "\n").encode()
native = []
for kind, version in (("kanji", "v2"), ("words", "v3")):
    for mode in ("reading", "meaning"):
        path = F / f"b207-native-{kind}-{version}" / (mode + "-review-v1") / "report.json"
        report = load(path)
        assert report["contentVersion"] == manifest["contentVersion"]
        assert report["manifestSha256"] == sha(manifest_raw) and report["exitCode"] == 0
        source_hashes = report["allKanjiHashes" if kind == "kanji" else "allWordHashes"]
        assert all(manifest["files"][name] == digest for name, digest in source_hashes.items())
        native.append({
            "kind": kind, "mode": mode, "report": str(path), "reportSha256": sha(path.read_bytes()),
            "inputSha256": report["inputSha256"], "resultLines": report["resultLines"],
            "control": report.get("control"), "limits": report["limits"],
        })
type_path = F / "b207-native-type-review-v1" / "report.json"
type_report = load(type_path)
assert type_report["contentVersion"] == manifest["contentVersion"]
assert type_report["manifestSha256"] == sha(manifest_raw)
files["native-results.json"] = encode({
    "snapshot": CURRENT, "manifestSha256": sha(manifest_raw), "runs": native,
    "type": {"report": str(type_path), "sha256": sha(type_path.read_bytes()),
             "parsedWordsPerStage": type_report["parsedWordsPerStage"],
             "casesPerStage": type_report["casesPerStage"],
             "unchangedGrading": type_report["unchangedGrading"], "limits": type_report["limits"]},
    "limits": "Fresh executions on the correction worktree before commit, exactly bound here to its signed bytes. Not a whole-app/device test. The136 retained 峰/ね exposures remain; the226 unsafe-control exposures are expected failures, not candidate failures.",
})
source = (F / "b207_final_author_binding.py").read_text("utf-8")
start, end = source.index("lint = Path"), source.index("sources = [")
files["readability-scope.txt"] = (
    "This is the original single-article Ada readability invocation, not n1_batch_tool lint.\n"
    "It has not been rerun for this scope clarification. The original narrow result was0; legacy N1 lint remains1.\n"
    f"Original generator SHA256: {sha(source.encode())}\n\n" + source[start:end]
).encode()
render = load(F / "b207-review-v1-render" / "results.json")
assert render["contentVersion"] == manifest["contentVersion"] and len(render["captures"]) == 4
paths = []
for row in render["captures"]:
    path = F / "b207-review-v1-render" / row["screenshot"]
    assert sha(path.read_bytes()) == row["screenshotSha256"]
    paths.append({"article": row["article"], "viewport": row["viewport"], "path": str(path),
                  "sha256": row["screenshotSha256"]})
    for table in row["facts"]["tables"]:
        if "rightEdgeCapture" in table:
            edge = F / "b207-review-v1-render" / table["rightEdgeCapture"]
            assert sha(edge.read_bytes()) == table["rightEdgeSha256"]
            paths.append({"article": row["article"], "viewport": "mobile table right edge",
                          "path": str(edge), "sha256": table["rightEdgeSha256"]})
assert len(paths) == 5
files["render-locations.json"] = encode({
    "snapshot": CURRENT, "captures": paths,
    "limits": "Four fresh full browser captures and one table edge, not Android/physical-phone/font acceptance. Other15 articles' original visual coverage is carried, not newly inspected.",
})
OUT.mkdir(exist_ok=False)
for name, raw in files.items():
    assert len(raw) <= 17000, (name, len(raw))
    (OUT / name).write_bytes(raw)
(OUT / "inventory.json").write_bytes(encode({
    name: {"sha256": sha(raw), "bytes": len(raw), "lines": len(raw.decode().splitlines())}
    for name, raw in files.items()
}))
print(json.dumps({"snapshot": CURRENT, "packet": str(OUT), "files": len(files),
                  "changedArticles": 2, "unchangedArticles": 15, "freshNativeRuns": 5,
                  "freshRenderImages": len(paths)}, ensure_ascii=False))
