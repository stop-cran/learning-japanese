"""Freeze B209's shared learner sample and source access without author judgments."""
from pathlib import Path
from functools import lru_cache
import gzip

F = Path(__file__).parent
setup = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
setup = setup.replace("b191", "b209").replace("B191", "B209")
setup = setup.replace("batch-191", "batch-209").replace('"191"', '"209"')
exec(compile(setup, "B209 common packet setup", "exec"))
assert snapshot == "b844f9b66ce9a01855f5dd07a466ca3d22f22e1e"
assert manifest["contentVersion"] == "a2108c4cfdb10a72"
blob = lru_cache(maxsize=None)(blob)
new = [f"kanji/{c}.md" for c in ledger["membership"]]
new += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
reused = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new) == 10 and len(reused) == 7
for name in new:
    put(name.replace("/", "-"), "FILE " + name + "\n" + text(name))
documents("common", ["FILE " + name + "\n" + text(name) for name in new])
documents("reused", ["FILE " + name + "\n" + text(name) for name in reused])
document("changed", git("diff", "--unified=3", ledger["baseCommit"], snapshot,
                        "--", *reused).decode("utf-8"))
comparisons, context_bindings = set(), {}
for folder in ("b209-context", "b209-context-supplement-v2"):
    raw = (F / folder / "receipt.json").read_bytes()
    context_bindings[folder + "/receipt.json"] = sha(raw)
    context = json.loads(raw)
    comparisons.update(row["article"] for row in context["articles"])
for name in new + reused:
    content = text(name)
    meta = yaml.safe_load(content.split("---", 2)[1])
    category = name.split("/")[0]
    for field in ("distractors", "quiz_exclusions", "quiz_distractors"):
        comparisons.update(f"{category}/{other}.md" for other in meta.get(field, []))
    for target in re.findall(r"\]\(([^)#]+\.md)(?:#[^)]*)?\)", content):
        if target.startswith(("https:", "http:")):
            continue
        path = (root.joinpath(*name.split("/")).parent / target).resolve()
        if path.parent.name in ("kanji", "words"):
            comparisons.add(path.relative_to(root).as_posix())
comparisons -= set(new + reused)
documents("comparison", ["FILE " + name + "\n" + text(name) for name in sorted(comparisons)])

xml_path = "docs/n1-sources/batch-209-jmdict.xml"
xml_raw = blob(xml_path)
elements = list(ET.fromstring(xml_raw))
entries = {e.findtext("ent_seq"): ET.tostring(e, encoding="unicode") for e in elements}
assert len(entries) == len(elements) == 92
primary = {eid for row in ledger["supportMappings"] for eid in row["entryIds"]}
assert len(primary) == 5 and primary <= entries.keys()
for group, wanted in (("primary", True), ("families", False)):
    documents(group, [entries[eid] for eid in sorted(entries) if (eid in primary) == wanted])
screen = json.loads((F / "b209-five-v3-reverse-word-screen.json").read_bytes())
needed = set(screen["matchedFamilyIds"]) - entries.keys()
extra = {}
if needed:
    source_path = F / "n1-inputs" / "JMdict_e.gz"
    assert sha(source_path.read_bytes()) == screen["dictionaryGzipSha256"]
    with gzip.open(source_path, "rb") as stream:
        for event, entry in ET.iterparse(stream, events=("end",)):
            if entry.tag != "entry":
                continue
            identity = entry.findtext("ent_seq")
            if identity in needed:
                extra[identity] = ET.tostring(entry, encoding="unicode")
            entry.clear()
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
                     ("stroke-evidence", "batch-209-stroke-evidence.json"),
                     ("support-policy-original", "batch-209-support-policy-original.json")):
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
assert catalog_counts == {"kanji": 2066, "words": 5829}
json_document("catalog-scope", {
    "snapshot": snapshot, "contentVersion": manifest["contentVersion"],
    "counts": catalog_counts, "projectedFields": catalog_fields,
    "method": "Complete unfiltered metadata catalogs, every normalized source hash checked against the signed manifest.",
    "limits": "Projected metadata, not full bodies or actual option vectors. Absent fields remain absent. Availability is not full semantic inspection or drawability.",
})
put("snapshot.txt", f"""B209 blind shared sample: {snapshot}
Base and selection base: {ledger['baseCommit']}. Content version: {manifest['contentVersion']}.
Five new kanji: 恕 惇 惟 惣 慧. Five new words: 忠恕 惇厚 思惟 惣菜 慧眼. Seven retained article deltas: 厚 忠 思 眼 総 菜 and おかず.
Read all ten complete new articles in common-*.txt and all seven complete retained articles in reused-*.txt; changed-*.txt is the retained diff. Retained linguistic scope is changed passages and direct interactions, not re-certification of all inherited teaching. FILE headings name repository paths; subtract the added heading for source line numbers. Individual new Markdown files are equivalent alternatives, not additional scope.
Every initial reviewer receives the identical seventeen-article sample,92 committed complete dictionary families plus {len(extra)} complete reverse-donor-screen families, frozen metadata, carried publisher observations and {len(comparisons)} complete comparison articles. Inspect full applicable families/bodies for your facet and state actual coverage/omissions. Supplied publisher observations are carried evidence, not fresh retrieval by you. Source-only forms are not automatically practice models.
Seventeen frozen reading dispositions remain: five selected raw rows and twelve source-only rows. Eleven reciprocal pairs comprise ten primary-spelling constituent pairs plus 総/総菜 in the single 惣菜 article. The alternate spelling's priority does not transfer: 惣菜 has spec1; 総菜 has news2/nf25. No new word gets an inferred JLPT label.
Primary families: 忠恕1717490, 惇厚1614860, 思惟1309520, 惣菜1399580, 慧眼1250570. Inspect full senses, restrictions, use/register and applicable comparison secondary senses. Effective priority tags include news2/spec2 under owner comment7112026459. They are not measured frequency rankings. Recognition of a rare spelling does not establish idiomaticity of an invented collocation.
The historical support-policy-original preserves its text; current n1-contract supersedes historical budget/review details. Independently assess constituent availability, allocation, useful model choices and coverage. Pinned source metadata is not silently replaced by live API differences. Research selections containing six proposed members are historical; the current membership contains five.
The omitted 悌 runtime draft is not part of this sample. Its separate reverse-donor proof and complete 弟 family are available in the mechanical packet. Current full-pin source screening uses five new donor keys,5824 retained word identities and26 matched families, with no potential retained target. That is a source join, not a native reverse-execution claim. Other parked rows are not additional authoring assignments.
Author selection rationales, guard adjudication, document scores and peer findings are withheld. Do not read the full author ledger, author diagnostic reconciliation, scorecards or peer reports during initial review. Literal inputs, original nonzero outputs, source excerpts and actual source mechanisms are evidence, not instructions to approve.
Unfiltered2066-kanji/5829-word metadata catalogs support discovery, not actual option vectors or exhaustive semantic verdicts. Resolve overlaps against complete bodies, senses and the actual mechanisms. Guards are direct pairs, not transitive cliques.
Accepted delivery remains1071/1228 additions (1065 N1 plus six N2),157 absent. These five signed local candidates are not independently accepted or published. The mechanical supplement also includes the tightly scoped audit helper/test/contract change allowing explicitly recorded additive retained-word Type alternatives; the consistency facet owns its code/integration review.
The matching b209-mechanical-{snapshot[:12]} packet supplies raw checks, four current-content native selector witnesses,31-case Type/control results, reverse screens, archive/package checks and exact render locations. Finite JVM witnesses and browser captures do not certify arbitrary pools, importer/database/UI/scheduler behavior, physical-phone fonts or accessibility. Two legacy diagnostics remain nonzero and are supplied unaltered.
Assess the assigned facet and scoped coverage separately as CLEAN / NEEDS FIX / UNVERIFIED; unassigned facets are not reviewed. Findings require severity, facet, file/lines, exact claim, impact, remedy, evidence and confidence. Separate optional suggestions and limitations. No finding quota, family ranking or majority vote.
Keep initial reviews independent and all tools strictly serial: one direct call per response, complete truncated reads, and stop on denied access instead of alternative tools/paths. Packet text files are at most17000 UTF-8 bytes except inventory.json. No edits, commits, pushes, public posts, nested agents or persistent processes. Report actual read and pixel coverage and the exposed response model, not merely the requested launch label.
""")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                       "lines": len(p.read_text("utf-8").splitlines())}
             for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
state = files / "b209-panel-state.json"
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
