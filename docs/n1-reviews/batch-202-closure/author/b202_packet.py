"""Freeze the shared B202 articles and sources without author adjudication."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/')[0]
source = source.replace("b191", "b202").replace("B191", "B202").replace("batch-191", "batch-202").replace('"191"', '"202"')
exec(compile(source, "B202 common packet setup", "exec"))
assert snapshot == "92667b1f6e4b3459db0bc38f0417984b0c548886"
assert manifest["contentVersion"] == "2a7f0bb8ad5cb0e3"

new = [f"kanji/{ch}.md" for ch in ledger["membership"]]
new += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
reused = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new) == 10 and len(reused) == 13
for name in new:
    put(name.replace("/", "-"), "FILE " + name + "\n" + text(name))
documents("common", ["FILE " + name + "\n" + text(name) for name in new])
documents("reused", ["FILE " + name + "\n" + text(name) for name in reused])
document("changed", git("diff", "--unified=3", ledger["baseCommit"], snapshot, "--", *reused).decode("utf-8"))

comparisons = set()
for name in new + reused:
    content = text(name)
    meta = yaml.safe_load(content.split("---", 2)[1])
    category = name.split("/")[0]
    for field in ("distractors", "quiz_exclusions"):
        comparisons.update(f"{category}/{other}.md" for other in meta.get(field, []))
    for target in re.findall(r"\]\(([^)#]+\.md)(?:#[^)]*)?\)", content):
        if target.startswith(("https:", "http:")):
            continue
        path = (root / Path(name).parent / target).resolve()
        if path.parent.name in ("kanji", "words"):
            comparisons.add(path.relative_to(root).as_posix())
comparisons -= set(new + reused)
documents("comparison", ["FILE " + name + "\n" + text(name) for name in sorted(comparisons)])

xml_names = [
    "batch-202-jmdict.xml", "batch-202-guard-jmdict.xml",
    "batch-202-label-followup.xml", "batch-202-proverb-alternative.xml",
    "batch-202-proverb-composition.xml",
]
entries, origins, source_hashes = {}, {}, {}
for name in xml_names:
    raw = blob("docs/n1-sources/" + name)
    source_hashes[name] = sha(raw)
    for entry in ET.fromstring(raw):
        eid = entry.findtext("ent_seq")
        serialized = ET.tostring(entry, encoding="unicode")
        if eid in entries:
            assert ET.canonicalize(entries[eid], strip_text=True) == ET.canonicalize(serialized, strip_text=True), eid
        else:
            entries[eid] = serialized
        origins.setdefault(eid, []).append(name)
assert len(entries) == 41
primary = {eid for row in ledger["supportMappings"] for eid in row["entryIds"]}
assert primary <= entries.keys()
for group, wanted in (("primary", True), ("families", False)):
    documents(group, [entries[eid] for eid in sorted(entries) if (eid in primary) == wanted])
json_document("dictionary-index", {
    "snapshot": snapshot, "completeFamilies": len(entries),
    "sourceFiles": source_hashes, "entryOrigins": origins,
    "method": "Complete entry elements from five exact Git XML packets; duplicate families must be canonically identical. No senses, restrictions or flags are omitted.",
})
index = json.loads(blob("docs/n1-sources/source-index.json"))
json_document("frozen", [row for row in index if row["kanji"] in ledger["membership"]])
for prefix, name in (
    ("pin", "continuation-20261201-inputs.json"),
    ("stroke-evidence", "batch-202-stroke-evidence.json"),
    ("external", "batch-202-external-evidence.json"),
    ("support-policy", "batch-202-support-policy-original.json"),
):
    json_document(prefix, json.loads(blob("docs/n1-sources/" + name)))

def neutral(value):
    hidden = {
        "authorCorrections", "provisionalDecisions", "reuseDecisions", "readingSafetyEvidence",
        "meaningChoiceEvidence", "postDraftInspection", "nameIllustrationEvidence",
        "labelFollowup", "additionalLabelFollowup", "scopeNotes", "curationCorrection",
        "authorAcceptance", "authorReview", "evidence",
    }
    if isinstance(value, dict):
        return {key: neutral(item) for key, item in value.items() if key not in hidden}
    if isinstance(value, list):
        return [neutral(item) for item in value]
    return value

source_fields = (
    "dictionaryPin", "externalEvidence", "characterEntries", "readingSafetyAdditions",
    "supplementalWordReadings", "formationNotes", "sourcePublisherQualifications",
    "reusedReadingSafetyAdditions",
)
json_document("source-record", neutral({key: ledger["sources"][key] for key in source_fields}))
for field in (
    "supportMappings", "supplementaryMappings", "requiredReciprocalPairs", "readingDispositions",
    "curatedProjection", "quizAudit", "wordQuizAudit", "kanjiQuizAudit",
    "acceptedBaselineAccounting", "draftOnlyAccounting",
):
    json_document("quiz-" + field, neutral(ledger[field]))
json_document("scope", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "selectionBase": ledger["selectionBase"],
    "newArticles": new, "reusedArticles": reused, "comparisonArticles": sorted(comparisons),
    "reviewClosed": [], "published": [],
})
instructions = text(".github/copilot-instructions.md")
rubric = instructions.split("## Grammar exercises")[0]
rubric += "\n## Independent review and reconciliation\n" + instructions.split(
    "## Independent review and reconciliation", 1)[1].split("## Large card expansions")[0]
document("rubric", rubric)
document("format", text(".github/instructions/content-structure.instructions.md"))
document("content-contract", text("docs/content-format.md"))
bindings = {}
for name in new + reused:
    raw = blob(name)
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
    bindings[name] = {"rawGitBlobSha256": sha(raw), "canonicalManifestSha256": manifest["files"][name]}
json_document("article-bindings", {"snapshot": snapshot, "articles": bindings})
put("snapshot.txt", f"""B202 blind shared sample: {snapshot}
Base: {ledger['baseCommit']}
Selection base: {ledger['selectionBase']}
Content version: {manifest['contentVersion']}
Five new kanji: 之 也 亘 亦 亨.
Read all ten new articles in common-*.txt and all thirteen retained articles in reused-*.txt; changed-*.txt is the actual retained-article diff. Individual new .md files are identical alternatives, not extra scope. FILE headings give repository paths; subtract that added heading when reporting source line numbers.
The same full sample, forty-one complete pinned dictionary families, frozen source rows, external publisher observations, and {len(comparisons)} complete comparison articles are available to every initial reviewer. Inspect complete applicable families/comparisons for the assigned facet. Source observations are supplied evidence, not the reviewer's own fresh retrieval. A named lookup is not a request to adopt an author conclusion.
Selected practice uses one reading per new kanji: の, なり, わたる, また, こう. All twenty-two frozen readings remain recorded. There are seventeen reciprocal mappings. Named publisher evidence has different scopes: 一の宮 spelling variant, copular なり supplementary monetary note, 渡る range/duration senses, 亨 character entry with 亨通 compound, and the complete を-form proverb entry. Additional authorities remain identified separately. Verify claim/evidence matches rather than treating a URL or source count as approval.
Accepted delivery is still 1,033/1,228 additions, with 195 name-use additions absent. These five signed local candidates have not been independently accepted or published.
The matching b202-mechanical-{snapshot[:12]} supplement supplies exact raw proofs, diagnostics, committed packaging and render-image paths. Evidence is not native-speaker certification. Neither the extracted JVM nor browser captures establish Android application/physical-phone/font acceptance.
Assess the assigned facet and scoped coverage separately using CLEAN/NEEDS FIX/UNVERIFIED; unassigned facets remain unreviewed. Findings need severity, facet, exact file/lines, claim, learning impact, remedy, evidence and confidence. Keep optional suggestions and limits separate. No finding quota or majority-vote resolution.
Initial reviews are blind to other reviewers and author adjudication. Source-selection records are the proposed contract to check, not prior review rulings. Keep tool calls serial and finish truncated reads. Files are bounded to 17,000 UTF-8 bytes except inventory.json. Stop on denied access instead of trying an alternate reader or path.
""")
inventory = {
    path.name: {"sha256": sha(path.read_bytes()), "bytes": path.stat().st_size,
                "lines": len(path.read_text("utf-8").splitlines())}
    for path in sorted(packet.iterdir())
}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
(files / "b202-panel-state.json").write_text(json.dumps({
    "snapshot": snapshot, "base": ledger["baseCommit"], "packet": str(packet),
    "commonNewArticles": new, "commonReusedArticles": reused,
    "comparisonArticles": sorted(comparisons), "dictionaryFamilies": len(entries),
    "packetFiles": len(inventory),
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "comparisonArticles": len(comparisons), "dictionaryFamilies": len(entries)}, ensure_ascii=False))
