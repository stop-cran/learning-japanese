"""Freeze B208's shared learner sample and source access without author judgments."""
from pathlib import Path
from functools import lru_cache
import gzip

F = Path(__file__).parent
setup = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
setup = setup.replace("b191", "b208").replace("B191", "B208")
setup = setup.replace("batch-191", "batch-208").replace('"191"', '"208"')
exec(compile(setup, "B208 common packet setup", "exec"))
assert snapshot == "fa197b9370bb546a22e550997e9005304c63e038"
assert manifest["contentVersion"] == "8d4d521d814c8152"
blob = lru_cache(maxsize=None)(blob)
new = [f"kanji/{c}.md" for c in ledger["membership"]]
new += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
reused = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new) == 12 and len(reused) == 7
for name in new:
    put(name.replace("/", "-"), "FILE " + name + "\n" + text(name))
documents("common", ["FILE " + name + "\n" + text(name) for name in new])
documents("reused", ["FILE " + name + "\n" + text(name) for name in reused])
document("changed", git("diff", "--unified=3", ledger["baseCommit"], snapshot,
                        "--", *reused).decode("utf-8"))
comparisons, context_bindings = set(), {}
for folder in ("b208-context", "b208-context-supplement", "b208-additional-sources"):
    raw = (F / folder / "receipt.json").read_bytes()
    context_bindings[folder + "/receipt.json"] = sha(raw)
    context = json.loads(raw)
    if "articles" in context:
        comparisons.update(row["article"] for row in context["articles"])
    else:
        assert folder == "b208-additional-sources"
        comparisons.update(context["articleSha256"])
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

xml_path = "docs/n1-sources/batch-208-jmdict.xml"
xml_raw = blob(xml_path)
elements = list(ET.fromstring(xml_raw))
entries = {e.findtext("ent_seq"): ET.tostring(e, encoding="unicode") for e in elements}
assert len(entries) == len(elements) == 144
primary = {eid for row in ledger["supportMappings"] for eid in row["entryIds"]}
assert len(primary) == 6 and primary <= entries.keys()
for group, wanted in (("primary", True), ("families", False)):
    documents(group, [entries[eid] for eid in sorted(entries) if (eid in primary) == wanted])
screen = json.loads((F / "b208-reverse-word-screen.json").read_bytes())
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
    "method": "Complete entry elements with readings, senses, restrictions and flags. Expanded ElementTree serializations, not original XML slices. The additional families are the full-pin reverse-donor screen's matches not already in the 144-family committed packet. Availability is not human semantic inspection.",
})
source_index = json.loads(blob("docs/n1-sources/source-index.json"))
json_document("frozen", [r for r in source_index if r["kanji"] in ledger["membership"]])
for prefix, name in (("pin", "continuation-20261201-inputs.json"),
                     ("stroke-evidence", "batch-208-stroke-evidence.json"),
                     ("support-policy-original", "batch-208-support-policy-original.json")):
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
assert catalog_counts == {"kanji": 2061, "words": 5824}
json_document("catalog-scope", {
    "snapshot": snapshot, "contentVersion": manifest["contentVersion"],
    "counts": catalog_counts, "projectedFields": catalog_fields,
    "method": "Complete unfiltered metadata catalogs, every normalized source hash checked against the signed manifest.",
    "limits": "Projected metadata, not full bodies or actual option vectors. Absent fields remain absent. Availability is not full semantic inspection or drawability.",
})
put("snapshot.txt", f"""B208 blind shared sample: {snapshot}
Base and selection base: {ledger['baseCommit']}. Content version: {manifest['contentVersion']}.
Six new kanji: 巴 巽 庄 弘 彦 彬. Six new words: 巴 巽位 庄屋 広報 俊彦 文質彬彬. Retained kanji: 位 俊 報 屋 広 文 質.
Read all twelve complete new articles in common-*.txt and all seven complete retained articles in reused-*.txt. changed-*.txt records the actual retained diff. Retained linguistic scope is changed passages and their interactions, not re-certification of unchanged teaching. Individual new .md files are equivalent alternatives, not extra scope. FILE headings name repository paths; subtract the added heading for original line numbers.
Every initial reviewer receives this identical sample, 144 committed complete dictionary families plus {len(extra)} complete reverse-donor-screen families, frozen metadata, carried publisher observations and {len(comparisons)} complete comparison articles. Inspect the full families/bodies applicable to your facet and state actual coverage/omissions. Supplied publisher observations are carried evidence, not your fresh retrieval. Source-only forms are not automatically practice models.
All eighteen frozen reading rows remain represented: six selected raw rows, twelve source-only, six queued keys. Thirteen reciprocal pairs include the six membership supports and seven retained constituent pairs. 弘 is supported by spelling 弘報 in primary article words/広報.md; inspect that spelling's own source restrictions and tags. Its primary written constituents are 広 and 報. Frozen arrays are preserved, supplemental publisher readings are separately qualified, and no new word inherits a JLPT label.
Primary families: 巴1470870, 巽位2842460, 庄屋1349360, 広報/弘報1593040, 俊彦1882280, 文質彬彬1622220. Inspect complete senses/restrictions and applicable comparison secondary senses. Recognition of a rare spelling does not establish idiomaticity of an invented rare collocation. Effective qualifying tags include news2/spec2 under owner comment7112026459; another spelling's priority tags do not transfer and tags are not a measured frequency ranking.
The historical support-policy-original preserves its original text; subsequent rules in n1-contract supersede its historical budget/review details. Independently assess priority alternatives, constituent availability, spelling/reading allocation, register and pedagogical usefulness. Source metadata is pinned; a live API difference does not silently replace it. JLPT uses the repository community-list policy, not an official test-vocabulary claim.
Author selection rationales, guard adjudication, document scores, formatting trials and peer findings are withheld. Do not read the full author ledger, author diagnostic reconciliation, scorecards or other reviewers' reports during initial review. Raw sources and literal cases are evidence, not an instruction to approve.
Unfiltered2061-kanji/5824-word metadata catalogs support label discovery, not actual option vectors or an exhaustive semantic verdict. Resolve overlaps using complete bodies, dictionary senses and actual mechanisms; guards are direct/symmetric, not transitive cliques.
Accepted delivery remains1065/1228 additions, with163 name-use rows absent. These six signed local candidates are not independently accepted or published. The omitted standalone 山彦 draft is not in this sample; a literal earlier native run is preserved separately as a diagnostic, not as an engine fix. Other parked/future rows are not additional review assignments.
The matching b208-mechanical-{snapshot[:12]} supplement supplies raw gates, four current-content native witnesses, Type controls, source screens, archive/package checks and exact render locations. Finite JVM witnesses, retained ports and browser captures do not certify arbitrary pools, full importer/database/UI behavior, physical-phone fonts or accessibility.
Use your assigned facet and scoped coverage separately: CLEAN / NEEDS FIX / UNVERIFIED. Do not mark unassigned facets reviewed. Findings need severity, facet, file/lines, exact claim, learning impact, remedy, evidence and confidence. Separate optional suggestions/limitations. No finding quota, model ranking or majority-vote resolution.
Initial reviewers remain independent. Keep tools strictly serial: one direct call per response; finish truncated reads. Files are at most17000 UTF-8 bytes except inventory.json. Use normal permissions and stop on denied access rather than alternative tools/paths. No edits, commits, pushes, public posts, subagents or persistent processes. Record actual read extents and the model exposed by execution, not merely the requested launch label.
""")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                       "lines": len(p.read_text("utf-8").splitlines())}
             for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
state = files / "b208-panel-state.json"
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
