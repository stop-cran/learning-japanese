"""Freeze B210's shared learner sample and source access without author judgments."""
from pathlib import Path
from functools import lru_cache
import gzip

F = Path(__file__).parent
setup = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
setup = setup.replace("b191", "b210").replace("B191", "B210")
setup = setup.replace("batch-191", "batch-210").replace('"191"', '"210"')
exec(compile(setup, "B210 common packet setup", "exec"))
assert snapshot == "8e681945b0c762b3504be9428eb998f1834bc587"
assert manifest["contentVersion"] == "8a2225bdb5d1b89f"
blob = lru_cache(maxsize=None)(blob)
new = [f"kanji/{c}.md" for c in ledger["membership"]]
new += sorted({r["article"] for r in ledger["supportMappings"] + ledger["supplementaryMappings"] if r["newArticle"]})
reused = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new) == 11 and len(reused) == 10
for name in new:
    put(name.replace("/", "-"), "FILE " + name + "\n" + text(name))
documents("common", ["FILE " + name + "\n" + text(name) for name in new])
documents("reused", ["FILE " + name + "\n" + text(name) for name in reused])
document("changed", git("diff", "--unified=3", ledger["baseCommit"], snapshot,
                        "--", *reused).decode("utf-8"))
comparisons, context_bindings = set(), {}
for folder in ("b210-context", "b210-context-supplement"):
    raw = (F / folder / "receipt.json").read_bytes()
    context_bindings[folder + "/receipt.json"] = sha(raw)
    context = json.loads(raw)
    comparisons.update(row["article"] for row in context["articles"])
for name in new + reused:
    content = text(name)
    meta = yaml.safe_load(content.split("---", 2)[1])
    category = name.split("/")[0]
    for field in ("distractors", "quiz_exclusions", "quiz_distractors", "typing_alternatives"):
        comparisons.update(f"{category}/{other}.md" for other in meta.get(field, []))
    for target in re.findall(r"\]\(([^)#]+\.md)(?:#[^)]*)?\)", content):
        if target.startswith(("https:", "http:")):
            continue
        path = (root.joinpath(*name.split("/")).parent / target).resolve()
        if path.parent.name in ("kanji", "words"):
            comparisons.add(path.relative_to(root).as_posix())
comparisons -= set(new + reused)
documents("comparison", ["FILE " + name + "\n" + text(name) for name in sorted(comparisons)])

xml_path = "docs/n1-sources/batch-210-jmdict.xml"
xml_raw = blob(xml_path)
elements = list(ET.fromstring(xml_raw))
entries = {e.findtext("ent_seq"): ET.tostring(e, encoding="unicode") for e in elements}
assert len(entries) == len(elements) == 120
primary = {eid for row in ledger["supportMappings"] + ledger["supplementaryMappings"] for eid in row["entryIds"]}
assert len(primary) == 8 and primary <= entries.keys()
for group, wanted in (("primary", True), ("families", False)):
    documents(group, [entries[eid] for eid in sorted(entries) if (eid in primary) == wanted])
screen = json.loads((F / "b210-six-v3-reverse-word-screen.json").read_bytes())
needed = set(screen["matchedFamilyIds"]) - entries.keys()
extra = {}
if needed:
    source_path = F / "n1-inputs" / "JMdict_e.gz"
    assert sha(source_path.read_bytes()) == screen["dictionaryGzipSha256"]
    pending = None
    with gzip.open(source_path, "rb") as stream:
        for event, entry in ET.iterparse(stream, events=("start", "end")):
            if pending is not None:
                identity = pending.findtext("ent_seq")
                if identity in needed:
                    extra[identity] = ET.tostring(pending, encoding="unicode")
                pending.clear()
                pending = None
            if event == "end" and entry.tag == "entry":
                pending = entry
    assert pending is None
    assert extra.keys() == needed
    documents("reverse-donor-families", [extra[eid] for eid in sorted(extra)])
json_document("dictionary-index", {
    "snapshot": snapshot, "committedCompleteFamilies": len(entries),
    "sourceFile": xml_path, "sourceSha256": sha(xml_raw), "primaryIds": sorted(primary),
    "committedEntryIds": sorted(entries), "additionalReverseScreenEntryIds": sorted(extra),
    "distinctCompleteFamiliesAvailable": len(entries) + len(extra),
    "supplementPinGzipSha256": screen["dictionaryGzipSha256"],
    "method": "Complete entry elements with readings, senses, restrictions and flags. Expanded ElementTree serializations, not original XML slices. The additional families are the full-pin reverse-donor screen's matches not already in the 120-family committed packet. Availability is not human semantic inspection.",
})
source_index = json.loads(blob("docs/n1-sources/source-index.json"))
json_document("frozen", [r for r in source_index if r["kanji"] in ledger["membership"]])
for prefix, name in (("pin", "continuation-20261201-inputs.json"),
                     ("stroke-evidence", "batch-210-stroke-evidence.json"),
                     ("support-policy-original", "batch-210-support-policy-original.json")):
    json_document(prefix, json.loads(blob("docs/n1-sources/" + name)))


def neutral(value):
    hidden = {"reason", "untaggedJustification", "authorDecisions", "originalAuthorSelection",
              "formation", "formationNotes", "senseBoundaries", "decisions", "authorChecks",
              "documentScoring", "meaningFallbackScreen", "disposition",
              "boundedGapSearch", "unadoptedSearches"}
    if isinstance(value, dict):
        return {k: neutral(v) for k, v in value.items() if k not in hidden}
    if isinstance(value, list):
        return [neutral(v) for v in value]
    return value


for field in ("dictionaryPin", "characterEntries", "readingSafetyAdditions",
              "readingSafetyQualifications", "reusedReadingSafetyAdditions",
              "supplementalWordReadings", "publisherObservations"):
    json_document("source-" + field, neutral(ledger["sources"][field]))
for field in ("supportMappings", "supplementaryMappings", "requiredReciprocalPairs",
              "readingDispositions", "curatedProjection", "acceptedBaselineAccounting",
              "draftOnlyAccounting"):
    json_document("scope-" + field, neutral(ledger[field]))
json_document("scope", {
    "snapshot": snapshot, "baseCommit": ledger["baseCommit"], "selectionBase": ledger["selectionBase"],
    "newArticles": new, "reusedArticles": reused, "comparisonArticles": sorted(comparisons),
    "comparisonContextBindings": context_bindings, "reviewClosed": [], "published": [],
})
instructions = text(".github/copilot-instructions.md")
rubric = instructions.split("## Grammar exercises", 1)[0]
rubric += "\n## Independent review and reconciliation\n" + instructions.split(
    "## Independent review and reconciliation", 1)[1].split("## Large card expansions", 1)[0]
document("rubric", rubric)
for prefix, name in (
    ("format", ".github/instructions/content-structure.instructions.md"),
    ("content-contract", "docs/content-format.md"), ("level-policy", "docs/jlpt-levels.md"),
    ("confusable-registry", "docs/confusable-words.md"),
    ("accuracy-agent", ".github/agents/kanji-accuracy-reviewer.agent.md"),
    ("consistency-agent", ".github/agents/content-consistency-reviewer.agent.md"),
    ("comprehension-agent", ".github/agents/kanji-comprehension-reviewer.agent.md"),
):
    document(prefix, text(name))
document("review-contract", text("REVIEW.md").split("## さっぱり:", 1)[0])
document("n1-contract", "### N1 kanji batches\n" + instructions.split(
    "### N1 kanji batches", 1)[1].split("## Worked example", 1)[0])
article_bindings = {}
for name in new + reused + sorted(comparisons):
    raw = blob(name)
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
    article_bindings[name] = {"rawGitBlobSha256": sha(raw),
                              "canonicalManifestSha256": manifest["files"][name]}
json_document("article-bindings", {"snapshot": snapshot, "articles": article_bindings})

catalog_counts, catalog_fields = {}, {}
for category in ("kanji", "words"):
    fields = (("kanji",) if category == "kanji" else ("word", "kanji")) + (
        "reading", "title", "type", "jlpt", "tags", "phonetic", "onyomi", "kunyomi",
        "quizOnyomi", "quizKunyomi", "distractors", "quiz_exclusions", "quiz_distractors",
        "typing_alternatives", "typing_hint")
    rows = []
    for name in sorted(n for n in manifest["files"]
                       if n.startswith(category + "/") and n.endswith(".md")):
        raw = root.joinpath(*name.split("/")).read_bytes()
        assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name], name
        meta = yaml.safe_load(raw.decode("utf-8").split("---", 2)[1])
        rows.append(json.dumps({"path": name, **{k: meta[k] for k in fields if k in meta}},
                               ensure_ascii=False, separators=(",", ":")) + "\n")
    documents("catalog-" + category, rows)
    catalog_counts[category], catalog_fields[category] = len(rows), list(fields)
assert catalog_counts == {"kanji": 2071, "words": 5835}
json_document("catalog-scope", {
    "snapshot": snapshot, "contentVersion": manifest["contentVersion"],
    "counts": catalog_counts, "projectedFields": catalog_fields,
    "method": "Complete unfiltered metadata catalogs, every normalized source hash checked against the signed manifest.",
    "limits": "Projected metadata, not full bodies or actual option vectors. Absent fields remain absent. Availability is not full semantic inspection or drawability.",
})
document("revision-from-initial", git(
    "diff", "--unified=3", "bb68643ca658ebbc8b895b06778a4246c76bdfed", snapshot,
    "--", *(new + reused)).decode("utf-8"))
put("snapshot.txt", f"""B210 expanded common sample: {snapshot}
Integrated base: {ledger['baseCommit']}; selection base: {ledger['selectionBase']}; contentVersion {manifest['contentVersion']}.
Five new kanji: 捷 捺 敦 斐 於. Six new words: 敏捷 押捺 斐然 正義の名において 押印 捺印. Ten retained article deltas: 印 敏 押 然 正 義 名 and 惇厚 速い 押す.
All facets receive the same21 complete learner articles:11 new in common-*.txt and10 retained in reused-*.txt. changed-*.txt compares retained passages against the integrated base; revision-from-initial-*.txt compares this whole learner scope against bb68643c. FILE headings identify canonical paths; subtract the added heading for original line numbers. Retained verdicts cover changed passages and direct interactions, not unrelated inherited teaching.
The two seal-peer articles are new to this review round. Assess their assigned facet independently from the text and sources; no peer report, author score or author adjudication is in these packets. An original reviewer may separately confirm their own earlier findings against the actual diff; this is not a second blind initial review of the unchanged original sample.
There are120 complete committed JMdict families, plus{len(extra)} additional complete reverse-screen families, and{len(comparisons)} complete comparison articles. The eight primary families cover all mapped articles, including1180480 押印 and1459700 捺印. Flags, spelling/reading restrictions, senses and parts of speech are complete. Read complete applicable families and actual comparison bodies for the assigned facet and state omissions.
Twenty frozen raw reading rows have dispositions: five selected and fifteen source-only. Eighteen reciprocal pairs cover all eight mapped articles, including the unchanged 惇/厚 links, the alternate 敦厚 and 正義の名に於て spellings, and supplementary rare 捷い recognition through 速い. No frozen baseline pair is newly activated. Mapping presence is not approval.
Source priority tags include news2/spec2 under owner comment7112026459. Form-specific priority, rare and search-only flags do not automatically transfer between spellings. Absence of a flag is not measured frequency. Metadata comes from the frozen source. No new word has an inferred JLPT level. Current contracts supersede obsolete delivery/review details in the historical support-policy capture.
Publisher observations are carried headed captures, not a fresh fetch by the reviewer. JapanDict is JMdict-derived, not independent lexical corroboration. The short-form/whole-expression distinction and mixed reading allocation remain explicit; dictionary recognition is not idiomatic-frequency evidence. The seal-peer source notes distinguish the JMdict action sense from Digital Daijisen's additional impression sense.
Complete unfiltered2071-kanji/5835-word metadata catalogs support discovery; they are not whole bodies or actual option vectors. Guards are direct pairs, not transitive cliques. Type, Meaning and Reading have different input/acceptance rules. An observed Wrong grade does not itself prove a Japanese answer invalid or an English clue unique.
Accepted delivery remains1076/1228 additions (1070 N1 plus six retained N2),152 absent. These five signed local candidates remain unpublished. The separate b210-mechanical-{snapshot[:12]} packet supplies raw current-content gates, four native selector witnesses,62-case Type/control results, exact-base reverse checks, full-pin reverse-word screen, archive/package bindings and current render locations.
Native runs and rendered bodies bind8a2225bdb5d1b89f. Finite JVM checks and GFM/local-CSS captures do not certify every pool, importer/database/scheduler/UI behavior, native Android or physical-phone fonts. Legacy lint exits1; no new audit/client/validator code belongs to this correction.
Assess the assigned facet and scoped coverage separately as CLEAN / NEEDS FIX / UNVERIFIED. Identify unassigned facets. Findings need severity, facet, file/lines, precise claim, impact, remedy, evidence and confidence. Keep optional suggestions and limits separate. No finding quota, majority vote or family ranking.
Keep review tools strictly serial: one direct tool call per response, complete truncated reads, and stop on denied access instead of alternate paths or tools. Text chunks are at most17000 UTF-8 bytes except inventory.json. No edits, commits, pushes, public posts, nested agents or persistent processes. Report actual file/pixel coverage and the exposed response model, not only the requested label.
""")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                       "lines": len(p.read_text("utf-8").splitlines())}
             for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
state = files / "b210-panel-state-v3.json"
assert not state.exists()
state.write_text(json.dumps({
    "snapshot": snapshot, "base": ledger["baseCommit"], "packet": str(packet),
    "commonNewArticles": new, "commonReusedArticles": reused,
    "comparisonArticles": sorted(comparisons), "dictionaryFamilies": len(entries),
    "additionalReverseScreenFamilies": sorted(extra), "catalogCounts": catalog_counts,
    "packetFiles": len(inventory),
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "comparisonArticles": len(comparisons), "dictionaryFamilies": len(entries),
                  "extraReverseFamilies": len(extra), "catalogCounts": catalog_counts},
                 ensure_ascii=False))
