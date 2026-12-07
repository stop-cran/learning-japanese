"""Freeze the identical B207 learner sample and neutral source access."""
from pathlib import Path
from functools import lru_cache

F = Path(__file__).parent
setup = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
setup = setup.replace("b191", "b207").replace("B191", "B207")
setup = setup.replace("batch-191", "batch-207").replace('"191"', '"207"')
exec(compile(setup, "B207 common packet setup", "exec"))
assert snapshot == "832e38bf973109d7bbac23b803214bafc272ffe8"
assert manifest["contentVersion"] == "494c5621c64b6a0a"
blob = lru_cache(maxsize=None)(blob)
new = [f"kanji/{c}.md" for c in ledger["membership"]]
new += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
reused = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new) == 11 and len(reused) == 6
for name in new:
    put(name.replace("/", "-"), "FILE " + name + "\n" + text(name))
documents("common", ["FILE " + name + "\n" + text(name) for name in new])
documents("reused", ["FILE " + name + "\n" + text(name) for name in reused])
document("changed", git("diff", "--unified=3", ledger["baseCommit"], snapshot,
                        "--", *reused).decode("utf-8"))
document("changed-ignore-cr", git("diff", "--ignore-cr-at-eol", "--unified=3",
                                  ledger["baseCommit"], snapshot, "--", *reused).decode("utf-8"))
context_raw = (F / "b207-context" / "receipt.json").read_bytes()
context = json.loads(context_raw)
comparisons = {row["article"] for row in context["articles"]}
assert len(comparisons) == 70
for name in new + reused:
    content = text(name)
    meta = yaml.safe_load(content.split("---", 2)[1])
    category = name.split("/")[0]
    for field in ("distractors", "quiz_exclusions", "quiz_distractors"):
        comparisons.update(f"{category}/{other}.md" for other in meta.get(field, []))
    for target in re.findall(r"\]\(([^)#]+\.md)(?:#[^)]*)?\)", content):
        if target.startswith(("https:", "http:")):
            continue
        path = (root / Path(name).parent / target).resolve()
        if path.parent.name in ("kanji", "words"):
            comparisons.add(path.relative_to(root).as_posix())
comparisons -= set(new + reused)
documents("comparison", ["FILE " + name + "\n" + text(name) for name in sorted(comparisons)])

xml_path = "docs/n1-sources/batch-207-jmdict.xml"
xml_raw = blob(xml_path)
elements = list(ET.fromstring(xml_raw))
entries = {e.findtext("ent_seq"): ET.tostring(e, encoding="unicode") for e in elements}
assert len(entries) == len(elements) == 147
primary = {eid for row in ledger["supportMappings"] for eid in row["entryIds"]}
assert len(primary) == 8 and primary <= entries.keys()
for group, wanted in (("primary", True), ("families", False)):
    documents(group, [entries[eid] for eid in sorted(entries) if (eid in primary) == wanted])
json_document("dictionary-index", {
    "snapshot": snapshot, "completeFamilies": len(entries), "sourceFile": xml_path,
    "sourceSha256": sha(xml_raw), "primaryIds": sorted(primary), "allEntryIds": sorted(entries),
    "method": "Complete entry elements from the committed packet; readings, senses, restrictions and flags intact. Expanded ElementTree serializations, not original XML byte slices. Availability is not proof that every unused candidate received a fresh linguistic read.",
})
source_index = json.loads(blob("docs/n1-sources/source-index.json"))
json_document("frozen", [r for r in source_index if r["kanji"] in ledger["membership"]])
for prefix, name in (("pin", "continuation-20261201-inputs.json"),
                     ("stroke-evidence", "batch-207-stroke-evidence.json"),
                     ("support-policy", "batch-207-support-policy-original.json")):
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
    "comparisonContextSha256": sha(context_raw), "reviewClosed": [], "published": [],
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
assert catalog_counts == {"kanji": 2055, "words": 5818}
json_document("catalog-scope", {
    "snapshot": snapshot, "contentVersion": manifest["contentVersion"],
    "counts": catalog_counts, "projectedFields": catalog_fields,
    "method": "Complete unfiltered primary metadata catalogs, each normalized source hash checked against the committed manifest.",
    "limits": "Projected metadata, not full bodies or actual option vectors. Absent fields remain absent. Availability is not a claim that every entry was linguistically inspected or is drawable.",
})
put("snapshot.txt", f"""B207 blind shared sample: {snapshot}
Base and selection base: {ledger['baseCommit']}. Content version: {manifest['contentVersion']}.
Five new kanji: 尭 峻 嵩 嶺 巌. Six new words: 尭尭 峻別 嵩 嵩む 分水嶺 巌壁. Retained: kanji/分.md, kanji/別.md, kanji/壁.md, kanji/水.md, words/岩.md, words/峰.md.
Read all eleven complete new articles in common-*.txt and all six complete retained articles in reused-*.txt. changed-*.txt records raw Git changes; changed-ignore-cr removes only end-of-line noise. 水's touched blob is normalized from CRLF to LF. The retained linguistic scope is its actual changed passages and interactions, not re-certification of unchanged teaching. Individual new .md files are equivalent alternatives, not extra scope. FILE headings name repository paths; subtract the added heading for original line numbers.
Every initial reviewer receives the same sample, all 147 complete applicable/context dictionary families, frozen metadata, neutral observations and {len(comparisons)} complete comparison articles. Inspect the full families and bodies applicable to the assigned facet and report exact actual coverage/omissions. Supplied publisher observations are carried evidence, not your fresh retrieval. Source-only forms are not automatically practice models.
All 17 frozen readings remain represented: eight selected raw rows, nine source-only and seven deduplicated queued keys. There are 14 required reciprocal pairs, including unchanged primary 岩/岩 and 峰/峰. The two retained word identities, levels, readings, constituents and exclusions stay fixed; they add qualified alternate-spelling recognition and Type-only hints. Four retained kanji gain scoped support material.
Supports: 尭尭1871470, 峻別1340990, 嵩1956520, 嵩む1372880, 分水嶺1503850, reused 峰1516250, 巌壁1839140, reused 岩1217270. Inspect full senses and restrictions, including relevant secondary senses in comparisons. Spelling recognition alone does not prove an invented rare collocation is idiomatic. Effective qualifying priority tags include news2/spec2 under owner comment7112026459. Another spelling's tags or unrestricted reading do not transfer; tags are not a measured frequency ranking. Independently assess priority alternatives, constituent availability, spelling/reading allocation and pedagogical usefulness.
Source metadata is pinned; a live API difference is not grounds to silently replace frozen arrays. JLPT uses the repository's community-list policy, not an official test-vocabulary claim. New words have no JLPT label; 岩 keeps N3, 峰 remains unlevelled.
Author selection rationales, guard adjudication, document scores, formatting trials and peer findings are withheld. Do not read the full author ledger, author diagnostic reconciliation, scorecards or other reviewers' reports during the initial review. Raw source facts, literal cases and their original outputs are common evidence, not an instruction to approve.
Unfiltered 2055-kanji/5818-word metadata catalogs support label discovery; they are not actual option vectors or an exhaustive semantic verdict. Resolve overlaps against complete bodies, dictionary senses and actual mechanisms; guards are direct and symmetric, not transitive cliques.
Accepted delivery remains 1060/1228 additions, with 168 name-use rows absent. These five signed local candidates are not independently accepted or published. The omitted standalone 巌/いわお article is not part of this sample; the kanji still retains a source-only row. Prior/future parked rows are not additional review assignments.
The matching b207-mechanical-{snapshot[:12]} supplement supplies original raw gates, native mechanisms and controls, current header/word-byte binding, archive/package checks and exact render locations. Finite JVM witnesses, ports, source screens and browser captures do not certify arbitrary pools, full importer/database/UI behavior, physical-phone fonts or accessibility.
Use the assigned facet and scoped coverage separately: CLEAN / NEEDS FIX / UNVERIFIED. Do not mark unassigned facets reviewed. Findings need severity, facet, file/lines, exact claim, learning impact, remedy, evidence and confidence. Separate optional suggestions and limitations. No finding quota, model ranking or majority-vote resolution.
Initial reviewers remain independent. Use strictly serial tool calls, one direct call per response; finish truncated reads. Files are at most 17000 UTF-8 bytes except inventory.json. Use normal permissions and stop on denied access rather than alternate tools or paths. No editing, commits, pushes, public posts, subagents or persistent processes. Record actual read extents and the model exposed by execution, not merely the requested launch label.
""")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                       "lines": len(p.read_text("utf-8").splitlines())}
             for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
state = files / "b207-panel-state.json"
assert not state.exists()
state.write_text(json.dumps({
    "snapshot": snapshot, "base": ledger["baseCommit"], "packet": str(packet),
    "commonNewArticles": new, "commonReusedArticles": reused,
    "comparisonArticles": sorted(comparisons), "dictionaryFamilies": len(entries),
    "catalogCounts": catalog_counts, "packetFiles": len(inventory),
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "comparisonArticles": len(comparisons), "dictionaryFamilies": len(entries),
                  "catalogCounts": catalog_counts}, ensure_ascii=False))
