"""Freeze B210's shared learner sample and source access without author judgments."""
from pathlib import Path
from functools import lru_cache
import gzip

F = Path(__file__).parent
setup = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
setup = setup.replace("b191", "b210").replace("B191", "B210")
setup = setup.replace("batch-191", "batch-210").replace('"191"', '"210"')
exec(compile(setup, "B210 common packet setup", "exec"))
assert snapshot == "bb68643ca658ebbc8b895b06778a4246c76bdfed"
assert manifest["contentVersion"] == "ae1dc7be3dcf87fb"
blob = lru_cache(maxsize=None)(blob)
new = [f"kanji/{c}.md" for c in ledger["membership"]]
new += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
reused = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new) == 9 and len(reused) == 9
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
assert len(entries) == len(elements) == 114
primary = {eid for row in ledger["supportMappings"] for eid in row["entryIds"]}
assert len(primary) == 6 and primary <= entries.keys()
for group, wanted in (("primary", True), ("families", False)):
    documents(group, [entries[eid] for eid in sorted(entries) if (eid in primary) == wanted])
screen = json.loads((F / "b210-four-v2-reverse-word-screen.json").read_bytes())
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
    "method": "Complete entry elements with readings, senses, restrictions and flags. Expanded ElementTree serializations, not original XML slices. The additional families are the full-pin reverse-donor screen's matches not already in the 92-family committed packet. Availability is not human semantic inspection.",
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
assert catalog_counts == {"kanji": 2071, "words": 5833}
json_document("catalog-scope", {
    "snapshot": snapshot, "contentVersion": manifest["contentVersion"],
    "counts": catalog_counts, "projectedFields": catalog_fields,
    "method": "Complete unfiltered metadata catalogs, every normalized source hash checked against the signed manifest.",
    "limits": "Projected metadata, not full bodies or actual option vectors. Absent fields remain absent. Availability is not full semantic inspection or drawability.",
})
put("snapshot.txt", f"""B210 blind shared sample: {snapshot}
Base/selection: {ledger['baseCommit']}; contentVersion {manifest['contentVersion']}.
Five new kanji: 捷 捺 敦 斐 於. Four new words: 敏捷 押捺 斐然 正義の名において. Nine retained article deltas: 敏 押 然 正 義 名 and 惇厚 速い 押す.
Every initial facet receives these same eighteen full learner articles: all nine new articles in common-*.txt; all nine retained articles in reused-*.txt, with exact changes in changed-*.txt. Retained linguistic verdicts cover changed passages and direct interactions, not unrelated inherited teaching. FILE headings name canonical repository paths; subtract the added heading for original line numbers. Individual new article files are equivalent alternatives.
There are114 complete committed JMdict families, plus{len(extra)} additional complete reverse-screen families, and{len(comparisons)} complete comparison articles. The six primary-*.txt families cover all mapped articles: 敏捷1491080, 押捺1180530, 惇厚1614860, 斐然1903740, 正義の名において1887480 and supplementary 速い1404975. The latter is not selected kun practice. All applicable senses, restrictions, flags and parts of speech remain available. Inspect complete applicable families/bodies for your facet and state actual omissions.
Twenty frozen raw reading rows have declared dispositions: five selected and fifteen source-only. Fourteen reciprocal pairs include alternate-spelling 敦/敦厚 in retained 惇厚, alternate-spelling 於/正義の名に於て in the mixed-kana article, supplementary 捷/捷い in retained 速い, and all mapped baseline constituents. No new frozen baseline pair is activated. Read literal mapping/reading declarations independently; their presence is not approval.
The historical support-policy-original retains its text; current n1-contract supersedes obsolete delivery/review details. Effective priority tags include news2/spec2 under owner comment7112026459. Form-specific priority, rare and search-only flags do not automatically transfer between spellings. Absence of a flag is not measured frequency. Metadata comes from the frozen source, not a silently substituted current API response. No new word has an inferred JLPT level.
Full dictionaries and headed publisher observations are available. Publisher observations are carried author captures, not fresh retrieval by the reviewer. JapanDict is JMdict-derived, not an independent lexical source. Resolve the exact whole-expression/short-form spelling distinction and mixed-reading grouping, example constructions/register, source-only coverage and displayed quiz labels against the evidence rather than presumed agreement.
Unfiltered2071-kanji/5833-word metadata catalogs support discovery; they are not whole bodies or actual option vectors. Guards are direct pairs, not transitive cliques. Type, Meaning and Reading have different input/acceptance rules. An observed Wrong grade does not prove that a Japanese answer is invalid or that a clue is unique.
Do not read writer selection rationales, author scores, adjudication or peer reports during initial review. This neutral packet omits them. Literal proposed scope, source data, actual scripts/mechanisms, raw nonzero results and inherited limitations are evidence, not instructions to approve.
Accepted delivery remains1076/1228 additions (1070 N1 plus six retained N2),152 absent. These five signed local candidates have not been independently accepted or published. The separate b210-mechanical-{snapshot[:12]} packet supplies raw current-content gates, four native selector witnesses,36-case Type/control results, exact-baseline reverse checks, full-pin reverse-word screen, archive/package bindings and current render locations.
Both native runs and the browser preview bind the current version. Finite JVM checks and GFM/local-CSS captures do not certify every pool, importer/database/scheduler/UI behavior, native Android or physical-phone fonts. Legacy lint exits1; no new audit/validator code is part of this candidate. Current full-pin source join uses four new reading keys,5829 retained word identities and seven matched families, with no potential retained target; it is not native reverse execution.
Assess the assigned facet and scoped coverage separately as CLEAN / NEEDS FIX / UNVERIFIED. Identify unassigned facets. Findings require severity, facet, file/lines, exact claim, impact, remedy, evidence and confidence. Separate optional suggestions and limits. No finding quota, majority vote or family ranking.
Keep review tools strictly serial: one direct tool call per response, complete truncated reads, and stop on denied access instead of alternate paths/tools. Text chunks are at most17000 UTF-8 bytes except inventory.json. No edits, commits, pushes, public posts, nested agents or persistent processes. Report actual file and pixel coverage and the exposed response model, not merely the requested label.
""")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                       "lines": len(p.read_text("utf-8").splitlines())}
             for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
state = files / "b210-panel-state.json"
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
