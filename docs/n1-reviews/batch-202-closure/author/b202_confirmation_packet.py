"""Bind the five-file B202 review follow-up without changing initial packets."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/')[0]
source = source.replace("b191", "b202").replace("B191", "B202").replace("batch-191", "batch-202").replace('"191"', '"202"')
source = source.replace('"b202-packet-"', '"b202-confirm-"')
exec(compile(source, "B202 confirmation packet setup", "exec"))
initial = "92667b1f6e4b3459db0bc38f0417984b0c548886"
assert snapshot == "02e92033219e8703616b1aa7d8e0fde3e32565da"
assert manifest["contentVersion"] == "d120cecf5f4d0fdc"
changed = git("diff", "--name-only", initial, snapshot, "--", "kanji", "words").decode().splitlines()
assert set(changed) == {
    "kanji/也.md", "words/にわたって.md", "words/一之宮.md", "words/也.md",
    "words/心頭を滅却すれば火も亦涼し.md",
}
put("learner.diff", git("diff", "--unified=5", initial, snapshot, "--", *changed).decode("utf-8"))
documents("revised", ["FILE " + name + "\n" + text(name) for name in changed])
json_document("source-followup", json.loads(blob("docs/n1-sources/batch-202-review-evidence.json")))
contract = text("docs/content-format.md").splitlines()
put("type-contract.txt", "\n".join(f"{i}: {contract[i-1]}" for i in range(157, 188)))
reader = F / "b202-reader-type-c253e"
reader_parts = []
for name, ranges in (
    ("WordQuizScreen.kt", [(51, 51), (85, 101), (164, 220)]),
    ("Words.kt", [(197, 199)]),
):
    rows = (reader / name).read_text("utf-8").splitlines()
    reader_parts.append("FILE " + name)
    for start, end in ranges:
        reader_parts.extend(f"{i}: {rows[i-1]}" for i in range(start, end + 1))
put("reader-type.txt", "\n".join(reader_parts))
json_document("reader-retrieval", json.loads((reader / "retrieval.json").read_bytes()))

original_manifest = json.loads(git("show", initial + ":manifest.json"))
changed_hashes = sorted(
    name for name, digest in manifest["files"].items()
    if original_manifest["files"].get(name) != digest
)
assert changed_hashes == sorted(changed)
all_articles = [f"kanji/{ch}.md" for ch in ledger["membership"]]
all_articles += [row["article"] for row in ledger["supportMappings"] if row["newArticle"]]
all_articles += sorted({row["article"] for row in ledger["changedReusedPassages"]})
assert len(all_articles) == len(set(all_articles)) == 23
bindings = {name: {"gitBlobSha256": sha(blob(name)), "manifestSha256": manifest["files"][name],
                  "changed": name in changed} for name in sorted(all_articles)}
for name, row in bindings.items():
    assert sha(blob(name).replace(b"\r\n", b"\n")) == row["manifestSha256"]
source_paths = [
    "batch-202-jmdict.xml", "batch-202-guard-jmdict.xml", "batch-202-label-followup.xml",
    "batch-202-proverb-alternative.xml", "batch-202-proverb-composition.xml",
    "batch-202-external-evidence.json", "batch-202-support-policy-original.json",
    "batch-202-stroke-evidence.json", "continuation-20261201-inputs.json", "source-index.json",
]
for name in source_paths:
    full = "docs/n1-sources/" + name
    assert blob(full) == git("show", initial + ":" + full), name
json_document("bindings", {
    "snapshot": snapshot, "initial": initial, "contentVersion": manifest["contentVersion"],
    "articles": bindings, "unchangedSourceFiles": source_paths,
    "initialCommonPacket": "b202-packet-" + initial[:12],
    "limits": "Unchanged bytes preserve prior evidence, not proof of an unread file's comprehension.",
})

native_path = F / "b202-review-native-guards" / "confirmation-02e920332" / "report.json"
native = json.loads(native_path.read_bytes())
assert native["observedHead"] == snapshot and not native["uncommittedChangesIncluded"]
assert native["contentVersion"] == manifest["contentVersion"] and native["exitCode"] == 0
assert native["allWordHashes"] == {p: h for p, h in manifest["files"].items() if p.startswith("words/")}
native_summary = {key: value for key, value in native.items() if key != "allWordHashes"}
native_summary.update(fullReportSha256=sha(native_path.read_bytes()),
                      wordCount=len(native["allWordHashes"]))
json_document("native-guard", native_summary)
document("native-stdout", (native_path.parent / "stdout.tsv").read_text("utf-8"))

preview = json.loads((F / "b202-confirm-preview" / "inventory.json").read_bytes())
assert preview["contentVersion"] == manifest["contentVersion"]
render_articles = [
    {"article": row["article"], "index": i, "changed": row["article"] in changed,
     "rawArticleSha256": row["rawSha256"]}
    for i, row in enumerate(preview["articles"])
]
for row in render_articles:
    raw = root.joinpath(*row["article"].split("/")).read_bytes()
    assert sha(raw) == row["rawArticleSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][row["article"]]
json_document("render-locations", {
    "snapshot": snapshot, "contentVersion": manifest["contentVersion"],
    "fullImages": str(F / "b202-confirm-render-final"),
    "rightEdgeImages": str(F / "b202-confirm-scroll-final"),
    "articles": render_articles,
    "limits": "GitHub Markdown API/local-CSS headless Edge at1280px and390px, not Android or a physical phone.",
})
for name, folder in (("layout", "b202-confirm-render-final"), ("scroll", "b202-confirm-scroll-final")):
    json_document(name, json.loads((F / folder / "results.json").read_bytes()))

example_rows = []
for row in ledger["supportMappings"]:
    if not row["newArticle"]:
        continue
    name = row["article"]
    lines = text(name).splitlines()
    start = lines.index("## Meaning") + 1
    stop = next(i for i in range(start, len(lines)) if lines[i].startswith("## "))
    examples = [i + 1 for i in range(start, stop) if lines[i].startswith("- ") and " — " in lines[i]]
    assert len(examples) == 2, (name, examples)
    example_rows.append({"article": name, "translatedExampleLines": examples})
json_document("example-shape", {
    "snapshot": snapshot, "articles": example_rows, "count": 10,
    "limits": "Structural count of actual translated sentences in Meaning, not distinct-context mastery or independent semantic approval. The proverb's second sentence is metalinguistic recognition.",
})
put("overview.txt", f"""B202 original-reviewer confirmation: {snapshot}
Initial reviewed snapshot: {initial}
Integrated base: {ledger['baseCommit']}
Content version: {manifest['contentVersion']}
Only five learner articles changed; learner.diff is their complete real diff. revised-*.txt supplies each entire revised article with FILE headings (subtract that heading for source line numbers). The other18 focal articles and the source files named in bindings are byte-unchanged. All23 article hashes are bound.
Read this overview, learner.diff and revised-*.txt. Use only your own original report, the revised sample and the evidence relevant to your facet; no peer report is included. Reconcile each of your findings as resolved, partially resolved, unresolved, withdrawn or optional, and check the actual changed passages for regressions. Return separate scoped-coverage and assigned-facet verdicts, with remaining limitations explicit.
The same initial common packet remains available for source/metadata/comparison coverage not completed initially. Source-followup is the author's scoped evidence and proposed disposition, not a review ruling. Complete applicable dictionary-family and source-entry checks rather than assuming a source count approves a claim.
The type contract expressly covers on-first mixed compounds. The proverb has no dedicated schema type and its body explicitly describes a whole mixed sentence. reader-type.txt shows the actual c253e Word study UI passing type to localizedWordPromptTag, whose fallback returns the raw tag, while origin tags are suppressed in the English prompt. This is a bounded source trace, not an Android UI run or a whole-app absence claim.
The fresh native witness uses30 literal pairs, both orders/directions,1920 partial and1088 full-corpus draws with zero failures. It does not certify arbitrary pools or semantic equivalence. Original red and intermediate green runs are retained separately.
Rendered final images are in the paths named by render-locations. The five changed article indexes are02,17,19,20,22; inspect desktop-NN.png/mobile-NN.png and the changed table ends mobile-02-right.png/mobile-22-right.png when relevant. Layout/scroll JSON is a machine observation, not an image inspection.
All five new word Meaning sections contain two translated sentences; counting them does not certify independent transfer contexts. Source references remain on the existing Dictionary lines.
Use serial tool calls and finish truncated reads. Normal in-place permissions apply; stop on denial instead of using an alternate path or tool. No edits, publication, native/phone/font certification or fresh live dictionary retrieval should be claimed unless actually performed.
""")
inventory = {
    path.name: {"sha256": sha(path.read_bytes()), "bytes": path.stat().st_size,
                "lines": len(path.read_text("utf-8").splitlines())}
    for path in sorted(packet.iterdir())
}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "files": len(inventory), "packet": str(packet)}, ensure_ascii=False))
