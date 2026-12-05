"""Bind fresh candidate checks and explicitly retained presentation evidence."""
import difflib
import hashlib
import json
import subprocess
from pathlib import Path

root, files = Path.cwd(), Path(__file__).parent


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", *args], cwd=root)


def read(name):
    return json.loads((files / name).read_bytes())


def body(raw):
    text = raw.decode("utf-8").replace("\r\n", "\n")
    return text.split("---", 2)[2].strip() if text.startswith("---\n") else text


snapshot = git("rev-parse", "HEAD").decode().strip()
assert snapshot == "a889f372d60b56792c7d8e768c6448e7d799aaf5"
assert not git("status", "--porcelain").strip()
old_name = "b199-author-draft-author-final.json"
new_name = "b199-author-draft-overlap-corrected.json"
old, new = read(old_name), read(new_name)
manifest = json.loads((root / "manifest.json").read_bytes())
ledger = json.loads((root / "docs/n1-sources/batch-199-progress.json").read_bytes())
version = new["contentVersion"]
assert version == manifest["contentVersion"] == "976b93ede9c97c83"
assert old["baseCommit"] == new["baseCommit"] == ledger["baseCommit"]
assert old["selectorHeaders"].keys() == new["selectorHeaders"].keys()
changed_headers = [name for name in old["selectorHeaders"]
                   if old["selectorHeaders"][name] != new["selectorHeaders"][name]]
assert set(changed_headers) == {
    f"words/{word}.md" for word in ("丘陵", "優雅", "悪霊", "陳列", "陶器", "雌", "雌雄")
}
for name, digest in new["files"].items():
    assert sha((root / name).read_bytes()) == digest, name
    committed = git("show", snapshot + ":" + name)
    assert committed.replace(b"\r\n", b"\n") == (root / name).read_bytes().replace(b"\r\n", b"\n"), name
kanji_headers = {name: digest for name, digest in new["selectorHeaders"].items()
                 if name.startswith("kanji/")}
assert kanji_headers == {name: digest for name, digest in old["selectorHeaders"].items()
                         if name.startswith("kanji/")}

new_articles = {f"kanji/{char}.md" for char in ledger["membership"]}
new_articles.update(row["article"] for row in ledger["supportMappings"] if row["newArticle"])
reused = {row["article"] for row in ledger["changedReusedPassages"]}
assert len(new_articles) == 25 and len(reused) == 13
articles = sorted(new_articles | reused)
old_folder = files / "b199-author-draft-author-final"
body_bindings, learner_diff = {}, ""
for name in articles:
    before, after = (old_folder / name).read_bytes(), (root / name).read_bytes()
    assert sha(before) == old["files"][name]
    assert body(before) == body(after), name
    body_bindings[name] = {
        "originalRawSha256": sha(before),
        "candidateRawSha256": sha(after),
        "unchangedRenderedBodySha256": sha(body(after).encode("utf-8")),
        "manifestSha256": manifest["files"][name],
    }
    learner_diff += "".join(difflib.unified_diff(
        before.decode("utf-8").splitlines(True), after.decode("utf-8").splitlines(True),
        fromfile="author-final/" + name, tofile="candidate/" + name,
    ))
(files / "b199-author-candidate.diff").write_text(learner_diff, "utf-8", newline="\n")

preview = read("b199-preview/inventory.json")
render = read("b199-render-author-final/results.json")
scroll = read("b199-scroll-author-final/results.json")
assert preview["contentVersion"] == render["contentVersion"] == scroll["contentVersion"] == old["contentVersion"]
assert {row["article"] for row in preview["articles"]} == set(articles)
assert len(render["captures"]) == 76 and len(scroll["records"]) == 23
for row in preview["articles"]:
    assert row["rawSha256"] == body_bindings[row["article"]]["originalRawSha256"]
for folder, rows in (("b199-render-author-final", render["captures"]),
                     ("b199-scroll-author-final", scroll["records"])):
    for row in rows:
        assert sha((files / folder / row["screenshot"]).read_bytes()) == row["screenshotSha256"]
for row in render["captures"]:
    assert row["facts"]["documentWidth"] <= row["facts"]["width"]
for row in scroll["records"]:
    assert row["rawArticleSha256"] == body_bindings[row["article"]]["originalRawSha256"]
    assert row["returnedToStart"] and row["after"]["left"] == row["after"]["max"]
    assert all(cell["fits"] for cell in row["after"]["lastColumn"])
assert {(row["article"], row["viewport"]) for row in render["captures"]
        if row["article"] in new_articles} == {
            (name, width) for name in new_articles for width in ("desktop", "mobile")
        }

gates = read("b199-gates-candidate/results.json")
assert gates == {
    "audit": 0, "quiz_safety": 0, "reading_exposure": 0, "reading_options": 1,
    "lint": 1, "meta_scan": 0, "word_quiz": 0, "budget": 0, "grammar": 0,
}
retained_diagnostics = ("reading_options", "reading_exposure", "meta_scan", "lint")
for name in retained_diagnostics:
    assert (files / "b199-gates-candidate" / (name + ".txt")).read_bytes() == (
        files / "b199-gates-author-final" / (name + ".txt")).read_bytes(), name
meta = read("b199-meta-delta-d8e321350e32b0bd.json")
assert len(meta["currentScanHashes"]) == 23
for name, digest in meta["currentScanHashes"].items():
    assert digest == sha((root / name).read_bytes()), name
readability_name = f"b199-readability-{version}.json"
readability = read(readability_name)
assert readability["contentVersion"] == version
assert {row["article"] for row in readability["articles"]} == set(articles)
for row in readability["articles"]:
    assert row["sha256"] == sha((root / row["article"]).read_bytes())
    if row["article"] in new_articles:
        assert row["exit"] == 0
readability_context = read("b199-readability-reconciliation-d8e321350e32b0bd/receipt.json")
assert [row for row in readability["articles"] if row["exit"]] == [
    readability_context["unchangedWholeArticleFailure"]
]
for name in ("b199-word-reading-proof.json", "b199-unguarded-meaning.json"):
    assert read(name)["snapshot"] == snapshot and read(name)["contentVersion"] == version
assert read("b199-native-source-binding.json")["contentSnapshot"] == snapshot
assert read("b199-overlap-regression-after.json")["currentContentVersion"] == version
assert read("b199-overlap-regression-after.json")["failures"] == 0

proof_names = [
    "b199-local-proofs.json", "b199-reverse-kanji.json", "b199-word-reading-proof.json",
    "b199-kanji-meaning-proof.json", "b199-meaning-regressions.json",
    "b199-unguarded-meaning.json", "b199-native-source-binding.json",
    "b199-overlap-regression-before.json", "b199-overlap-regression-after.json",
    "b199-reading-regression-initial.json", "b199-reading-regression-author-final.json",
    "b199-reading-reconciliation.json", "b199-meta-delta-d8e321350e32b0bd.json",
    "b199-meta-context-d8e321350e32b0bd.json", readability_name,
    "b199-readability-reconciliation-d8e321350e32b0bd/receipt.json",
    "b199-preview/inventory.json", "b199-render-author-final/results.json",
    "b199-scroll-author-final/results.json", "b199-author-candidate.diff",
    f"b199-manifest-{snapshot[:12]}.json", f"b199-package-check-{snapshot[:12]}.txt",
]
proof_names += [path.relative_to(files).as_posix()
                for path in sorted((files / "b199-gates-candidate").iterdir()) if path.is_file()]
record = {
    "snapshot": snapshot, "baseCommit": new["baseCommit"], "contentVersion": version,
    "uncommittedChangesIncluded": False,
    "capture": new_name, "captureSha256": sha((files / new_name).read_bytes()),
    "previousCapture": old_name, "previousCaptureSha256": sha((files / old_name).read_bytes()),
    "changedSelectorHeaders": changed_headers,
    "unchangedKanjiHeaders": len(kanji_headers),
    "selectorHeadersDigest": new["selectorHeadersDigest"],
    "articles": body_bindings,
    "freshCandidateExecutions": [
        "raw gates", "legacy diagnostic reconciliation", "word-reading",
        "reverse-kanji", "kanji-meaning", "41 word-pair proof",
        "two unpaired word targets", "38-article readability",
        "retained native-source hash verification", "committed archive and package checks",
    ],
    "retainedEvidence": {
        "originalContentVersion": old["contentVersion"],
        "identicalRawDiagnostics": list(retained_diagnostics),
        "metadataScanInputs": meta["currentScanHashes"],
        "focusedReading": "Retains the earlier 44-pool correction run. All kanji selector headers are unchanged; candidate reading-options/exposure outputs are byte-identical. No fresh 44-pool execution is claimed.",
        "metadata": "Original null-snapshot and uncommitted-draft attribution is preserved. All 23 scan inputs and the complete raw scan output are identical at the candidate.",
        "readability": "Fresh current-article execution repeats only the same whole-file 審 failure. Its old exact-base reproduction and separately passing added backlink still apply.",
        "rendering": "76 captures and 23 scroll traces remain attributed to d8e321350e32b0bd. All 38 rendered body inputs are byte-identical after the preview's documented frontmatter removal/normalization. The seven changed word headers are not rendered. This is input binding, not a new screenshot run.",
    },
    "authorVisualObservations": {
        "fullyInspectedNewArticlesAtBothWidths": sorted(new_articles),
        "newKanjiRightEdgesInspected": sorted(name for name in new_articles if name.startswith("kanji/")),
        "limits": "Fifty full-page images and ten new-kanji table edges were actually inspected across the preceding authoring turns. Other retained articles have captured and mechanically checked layouts; no fresh complete manual visual review of all thirteen retained bodies is claimed.",
    },
    "proofSha256": {name: sha((files / name).read_bytes()) for name in proof_names},
    "limits": [
        "Raw reading_options remains red with three problems, legacy lint with 28 errors/29 warnings, and whole-file readability on 審. Narrow reconciliations do not relabel those commands green.",
        "Original metadata-delta strict assertion failed on two dictionary-name matches; that failure and contextual explanation remain intact.",
        "Word-pair counterfactual removes all fifteen new targets' exclusions; the ten-edge actual-delta proof is separate.",
        "Retained ports and browser captures do not certify arbitrary pools, native execution, phone acceptance or linguistic naturalness.",
        "No independent review or publication has occurred."
    ],
}
out = files / "b199-evidence/author-final-binding.json"
assert not out.exists(), out
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "snapshot": snapshot, "changedHeaders": len(changed_headers),
    "unchangedBodies": len(body_bindings), "unchangedKanjiHeaders": len(kanji_headers),
    "boundProofFiles": len(proof_names), "rawGateCodes": gates,
}, ensure_ascii=False))
