"""Record B207's exact unpublished source, runtime, retained-delta and quiz scope."""
from pathlib import Path
import copy
import difflib
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "b9228b49c381aa1ddbd9478e49e4d9996cbe5420"
MEMBERS = list("尭峻嵩嶺巌")
PREP, DEST = F / "b207-prepared-v1", ROOT / "docs" / "n1-sources"
RETAINED = ["kanji/別.md", "kanji/分.md", "kanji/水.md", "kanji/壁.md",
            "words/岩.md", "words/峰.md"]
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import metadata, metadata_and_hint, reused_changes, support_spelling, teachable_lexical_pair
from audit_n1_pilot import offered_keys

sha = lambda raw: hashlib.sha256(raw).hexdigest()


def git(name):
    return subprocess.check_output(["git", "show", f"{BASE}:{name}"], cwd=ROOT)


def save(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


def preserve(path, raw):
    assert not path.exists(), path
    path.write_bytes(raw)


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not (DEST / "batch-207-progress.json").exists()
selection = json.loads((F / "b207-draft-v2" / "selection.json").read_bytes())
source_raw = git("docs/n1-sources/source-index.json")
source = {r["kanji"]: r for r in json.loads(source_raw)}
before = json.loads(git("manifest.json"))
current_raw = (ROOT / "manifest.json").read_bytes()
current = json.loads(current_raw)
pending = [r for r in source.values() if r["statusAtFreeze"] == "pending"]
present = [r for r in pending if r["article"] in before["files"]]
assert len(source) == 1232 and len(pending) == 1228 and len(present) == 1060
levels = [metadata(ROOT, r["article"])["jlpt"] for r in present]
assert levels.count(1) == 1054 and levels.count(2) == 6
assert len(current["files"]) - len(before["files"]) == 16
for name in ("source-index.json", "baseline-word-candidates.json"):
    assert (DEST / name).read_text("utf-8") == git("docs/n1-sources/" + name).decode().replace("\r\n", "\n")
dictionary = json.loads((PREP / "lexical-selection.json").read_bytes())
packet = (PREP / "families.xml").read_bytes()
assert sha(packet) == dictionary["xmlSha256"]
families = {e.findtext("ent_seq"): e for e in ET.fromstring(packet)}
assert list(families) == dictionary["entryIds"] and len(families) == 147

support, supplementary = [], []
for chosen in selection["selections"]:
    c, name = chosen["kanji"], chosen["article"]
    meta, entry = metadata(ROOT, name), families[chosen["entryId"]]
    spelling = chosen["spelling"]
    senses = [chosen["senseNumber"], *chosen["additionalSenseNumbers"]]
    assert all(teachable_lexical_pair(entry, spelling, meta["reading"], n) for n in senses)
    written = next(e for e in entry.findall("k_ele") if e.findtext("keb") == spelling)
    reading = next(e for e in entry.findall("r_ele") if e.findtext("reb") == meta["reading"])
    assert not written.findall("ke_inf") and not reading.findall("re_inf")
    row = {
        "kanji": c, "article": name, "newArticle": not chosen["reuse"],
        "primaryReading": meta["reading"], "entryIds": [chosen["entryId"]],
        "senseNumbers": senses, "senseNumber": senses[0],
        "priorityTags": [n.text for n in written.findall("ke_pri")],
        "readingPriorityTags": [n.text for n in reading.findall("re_pri")],
        "spellingFlags": [], "readingFlags": [],
        "senseFlags": [n.text for n in entry.findall("sense")[senses[0]-1].findall("misc")],
        "reason": chosen["rationale"],
    }
    if chosen["reuse"]:
        row["spelling"] = spelling
    if not row["priorityTags"]:
        row["untaggedJustification"] = chosen["rationale"]
    support.append(row)
    for other in meta["kanji"]:
        if other == c:
            continue
        assert f"kanji/{other}.md" in before["files"]
        extra = copy.deepcopy(row)
        extra["kanji"] = other
        extra.pop("spelling", None)
        extra.pop("untaggedJustification", None)
        canonical = next(e for e in entry.findall("k_ele") if e.findtext("keb") == meta["word"])
        extra["priorityTags"] = [n.text for n in canonical.findall("ke_pri")]
        extra["reason"] = (
            "Existing primary constituent pair is checked and retained unchanged, including the baseline reuse."
            if chosen["reuse"] else
            "Exact reciprocal support link on a retained constituent; preserve identity, level, metadata and reading curation."
        )
        supplementary.append(extra)
pairs = support + supplementary
assert len(support) == 8 and len(supplementary) == 6
assert len({(r["kanji"], r["article"]) for r in pairs}) == 14
for row in pairs:
    name = row["article"]
    meta = metadata(ROOT, name)
    support_spelling(row, meta, (ROOT / name).read_text("utf-8"), row["kanji"],
                     [families[e] for e in row["entryIds"]])
    assert row["newArticle"] == (name not in before["files"])
    if row["newArticle"]:
        assert "jlpt" not in meta

reasons = {
    "kanji/別.md": "Add 峻別 to the ベツ row and Common words, with its dictionary ID; preserve all prior metadata and unrelated prose.",
    "kanji/分.md": "Add 分水嶺 to the ブン row and Common words, with its dictionary ID; preserve the original metadata, curation and rare glyph.",
    "kanji/水.md": "Add 分水嶺 to the スイ row and Common words, with its dictionary ID; preserve the original metadata and curation.",
    "kanji/壁.md": "Add 巌壁 with the actual がんぺき word reading to ヘキ and Common words; correct only the directly stale no-word-article sentence.",
    "words/岩.md": "Recognize 巌/いわ without creating a duplicate primary article; distinguish the poetic いわお noun and request 山 above 石 in Type.",
    "words/峰.md": "Recognize 嶺/みね in the mountain sense only; keep 峰's identity and ask for 山 on the left in Type.",
}
reused, hint_controls = [], []
for name in RETAINED:
    old = git(name).decode().replace("\r\n", "\n")
    new = (ROOT / name).read_text("utf-8")
    a, b = old.splitlines(keepends=True), new.splitlines(keepends=True)
    operations = [op for op in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes()
                  if op[0] != "equal"]
    assert operations
    start_a, start_b = max(0, operations[0][1]-1), max(0, operations[0][3]-1)
    end_a, end_b = operations[-1][2], operations[-1][4]
    old_part, new_part = "".join(a[start_a:end_a]), "".join(b[start_b:end_b])
    while old.count(old_part) != 1 and start_a and start_b:
        start_a -= 1
        start_b -= 1
        old_part, new_part = "".join(a[start_a:end_a]), "".join(b[start_b:end_b])
    row = {"article": name, "before": old_part, "after": new_part, "reason": reasons[name],
           "baseGitSha256": sha(git(name)), "draftNormalizedSha256": sha(new.encode())}
    old_meta, old_hints = metadata_and_hint(old)
    new_meta, new_hints = metadata_and_hint(new)
    assert old_meta == new_meta, name
    if name.startswith("words/"):
        expected = {"words/岩.md": "山 above 石", "words/峰.md": "山 on the left"}[name]
        assert old_hints == [] and new_hints == [("typing_hint", expected, False)]
        row["typingHintChange"] = {"before": None, "after": expected,
                                   "reason": "The real Type grader rejects the newly taught alternative spelling; this shape cue names the preserved primary spelling without changing grading."}
    else:
        assert old_hints == new_hints
    reused_changes(old, new, [row])
    if "typingHintChange" in row:
        undeclared = {k: v for k, v in row.items() if k != "typingHintChange"}
        try:
            reused_changes(old, new, [undeclared])
        except ValueError as error:
            assert str(error) == "Reused metadata changed outside recorded safeguards"
            hint_controls.append({"article": name, "declaredAccepted": True,
                                  "undeclaredRejected": True, "error": str(error)})
        else:
            raise AssertionError("The undeclared hint change was incorrectly accepted")
    reused.append(row)

source_only_ids = {
    ("尭", "たか.い"): [], ("峻", "けわ.しい"): ["1260530"], ("峻", "たか.い"): [],
    ("嵩", "スウ"): ["1886630"], ("嵩", "シュウ"): [], ("嵩", "たか.い"): [],
    ("嶺", "リョウ"): [], ("巌", "いわお"): ["2801250"], ("巌", "けわ.しい"): [],
}
dispositions, projections, quiz, characters = [], [], {}, {}
observations = json.loads((PREP / "publisher-observations.json").read_bytes())
for c in MEMBERS:
    meta = metadata(ROOT, f"kanji/{c}.md")
    text = (ROOT / "kanji" / f"{c}.md").read_text("utf-8")
    table = text.split("## Readings\n", 1)[1].split("## Common words", 1)[0]
    for kind, field, selected_field in (
        ("on", "onyomi", "quizOnyomi"), ("kun", "kunyomi", "quizKunyomi")
    ):
        for raw in meta[field]:
            selected = raw in meta[selected_field]
            row = {"kanji": c, "kind": kind, "reading": raw, "selected": selected}
            if selected:
                chosen, = [r for r in selection["selections"] if
                           (r["kanji"], r["kind"], r["sourceReading"]) == (c, kind, raw)]
                row.update(article=chosen["article"], entryIds=[chosen["entryId"]],
                           reason=chosen["rationale"])
            else:
                line, = [s for s in table.splitlines() if s.startswith(f"| {raw} |")]
                row.update(sourceOnly=True, entryIds=source_only_ids[(c, raw)],
                           reason=line.split("|", 3)[3].strip().removesuffix("|").strip())
                if (c, raw) == ("巌", "いわお"):
                    row["reason"] += " The new word question exposed valid いわ in 64/64 stocked draws; defer the article and practice key, not the frozen reading."
            dispositions.append(row)
    projections.append({"kanji": c, "quizOnyomi": meta["quizOnyomi"],
                        "quizKunyomi": meta["quizKunyomi"],
                        "onKeys": offered_keys(meta["quizOnyomi"]),
                        "kunKeys": offered_keys(meta["quizKunyomi"])})
    quiz[c] = {"title": meta["title"], "distractors": meta["distractors"],
               "labels": [metadata(ROOT, f"kanji/{v}.md")["title"] for v in meta["distractors"]]}
    characters[c] = {**observations["characters"][c], "on": meta["onyomi"],
                     "kun": meta["kunyomi"], "readings": meta["onyomi"] + meta["kunyomi"],
                     "strokes": meta["strokes"],
                     "readingInventorySource": "Frozen KANJIDIC2 arrays; not a claim that the publisher lists every frozen reading."}
assert len(dispositions) == 17 and sum(r["selected"] for r in dispositions) == 8
assert sum(len(r["onKeys"]) + len(r["kunKeys"]) for r in projections) == 7
words = sorted({r["article"][6:-3] for r in support if r["newArticle"]})
assert len(words) == 6
word_guards = [{"word": w, "exclude": metadata(ROOT, f"words/{w}.md")["quiz_exclusions"]} for w in words]
assert sum(len(r["exclude"]) for r in word_guards) == 21
kanji_guards = [{"kanji": c, "exclude": metadata(ROOT, f"kanji/{c}.md")["quiz_exclusions"]} for c in MEMBERS]
assert len({tuple(sorted((r["kanji"], v))) for r in kanji_guards for v in r["exclude"]}) == 37
paths = {f"kanji/{c}.md" for c in MEMBERS} | {f"strokes/{c}.json" for c in MEMBERS}
paths |= {r["article"] for r in support} | set(RETAINED)
assert len(paths) == 22
for name in paths:
    assert sha((ROOT / name).read_bytes().replace(b"\r\n", b"\n")) == current["files"][name], name
membership = {"schemaVersion": 1, "batch": "207", "selectionBase": BASE,
              "baseCommit": BASE, "membership": MEMBERS,
              "members": [{"kanji": c, "sourceRow": source[c]["sourceRow"]} for c in MEMBERS]}
ledger = {
    "schemaVersion": 1, "batch": "207", "governingIssue": 60,
    "base": BASE, "baseCommit": BASE, "selectionBase": BASE,
    "members": MEMBERS, "membership": MEMBERS, "drafted": MEMBERS,
    "runtimePublished": False, "status": "local-draft-awaiting-independent-review",
    "selectionReason": "Five eligible members of the next bounded name-use window; no scope expansion for missing constituents. Defer only the unsafe new 巌/いわお word question.",
    "acceptedBaselineAccounting": {"sourceRows": 1232, "frozenAdditions": 1228,
        "preexistingSourceMembers": 4, "delivered": 1060, "n1": 1054, "preservedN2": 6,
        "remaining": 168, "remainingJoyo": 0, "remainingNameUse": 168},
    "draftOnlyAccounting": {"newKanji": 5, "newWords": 6, "reusedWords": 2,
        "newStrokeFiles": 5, "manifestFiles": len(current["files"]),
        "runtimeAggregateFiles": sum(len(v) for v in current.values() if isinstance(v, dict)),
        "notYetDelivered": MEMBERS},
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[r["kanji"], r["article"]] for r in pairs],
    "reciprocalPairScope": "Fourteen total: eight new-member mappings, four changed retained-constituent pairs, and two already reciprocal unchanged primary 岩/岩 and 峰/峰 pairs. Incidental mentions are not new support mappings.",
    "changedReusedPassages": reused,
    "dictionaryPackets": [{"selection": "batch-207-lexical-selection.json", "xml": "batch-207-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz,
    "wordQuizAudit": {"directExclusions": word_guards,
        "scope": "Twenty-one literal direct pairs; not a transitive clique or a claim that distinct English titles prove semantic safety."},
    "kanjiQuizAudit": {"directExclusions": kanji_guards,
        "scope": "Thirty-seven distinct direct pairs. Include the publisher's 峻 large/great sense against 大, and 尭 nobility against 尊/貴. Native pair tests verify only the declared pairs."},
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json", "dictionaryChecks": dictionary,
        "characterEntries": characters,
        "readingSafetyAdditions": {"尭": [], "峻": ["きびしい", "おおきい"], "嵩": [], "嶺": ["ね"], "巌": ["がけ"]},
        "readingSafetyQualifications": "Supplemental dictionary recognition does not change frozen metadata or create selected keys.",
        "reusedReadingSafetyAdditions": {}, "supplementalWordReadings": {"峰": ["ね"]},
        "publisherObservations": observations,
        "research": json.loads((F / "b207-research" / "baseline.json").read_bytes()),
        "comparisonContext": json.loads((F / "b207-context" / "receipt.json").read_bytes()),
        "additionalAuthorComparisons": ["kanji/大.md", "kanji/尊.md", "kanji/貴.md"],
        "authorRevision": selection["authorRevision"], "heldWindowRows": selection["held"],
        "sourceIndexGitSha256": sha(source_raw),
        "baselineCandidatesGitSha256": sha(git("docs/n1-sources/baseline-word-candidates.json")),
    },
    "sourceRows": [source[c] for c in MEMBERS],
    "strokeEvidence": "batch-207-stroke-evidence.json",
    "policy": {
        "support": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7058679348",
        "priorityExtension": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7112026459",
        "review": "Three blind verified-family facets, serial reviewer processes and tools. Author/coordinator diagnostics are not independent acceptance.",
    },
    "reviewClosed": [], "published": [],
    "limits": [
        "No independent review or publication yet. Draft accounting is not delivered progress.",
        "Native checks are finite. Starter preferred-donor lower bounds are 1 for 尭, 2 for 峻/嵩, and 3 for both 嶺 and both 巌 keys; the first three still exercise fallback.",
        "嶺 has three safe preferred suppliers in the tested Starter pool; this does not guarantee every arbitrary partial pool.",
        "The pre-existing 峰 Word Reading issue 70 produces 136 tracked ね exposures in the current diagnostic; it is not called a clean baseline Reading result.",
        "New 巌/いわお whole-word practice was withdrawn after 64/64 wrong-alternative exposures. The valid reference reading remains.",
        "Type cues select spellings without changing grading; no exhaustive semantic prompt-uniqueness, UI, importer/Room, scheduler or phone claim.",
        "Existing Android rare-glyph/font issue 147 remains separate; retained 分's earlier 𠆢 is unchanged.",
        "Across this batch, eight selected raw rows produce seven queued keys because かさ and かさ.む share one kanji stem; they are not two independent pronunciations or transfer tasks.",
    ],
}
preserve(DEST / "batch-207-jmdict.xml", packet)
save(DEST / "batch-207-lexical-selection.json", {"schemaVersion": 1, "batch": "207", **dictionary})
save(DEST / "batch-207-stroke-evidence.json", {"baseCommit": BASE, "strokes": selection["strokes"]})
preserve(DEST / "batch-207-support-policy-original.json",
         (DEST / "batch-206-support-policy-original.json").read_bytes())
save(DEST / "batch-207-membership.json", membership)
save(DEST / "batch-207-progress.json", ledger)
save(PREP / "retained-hint-controls.json", hint_controls)
snapshot = F / "b207-draft-v3"
assert not snapshot.exists()
snapshot.mkdir()
for name in sorted(paths):
    path = snapshot.joinpath(*name.split("/"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((ROOT / name).read_bytes().replace(b"\r\n", b"\n"))
preserve(snapshot / "manifest.json", current_raw)
save(snapshot / "inventory.json", {
    p.relative_to(snapshot).as_posix(): {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size}
    for p in sorted(snapshot.rglob("*")) if p.is_file()
})
print(json.dumps({"batch": 207, "families": len(families), "reciprocalPairs": len(pairs),
                  "changedRetainedArticles": len(reused), "hintNegativeControls": hint_controls,
                  "selectedRawRows": 8, "queuedKeys": 7, "sourceOnly": 9,
                  "contentVersion": current["contentVersion"], "published": False}, ensure_ascii=False))
