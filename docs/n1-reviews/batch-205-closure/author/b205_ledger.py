"""Bind B205's unpublished tree without changing existing identities or curation."""
from pathlib import Path
import copy
import difflib
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "03ab49d3433cd84540495b3de317877f33a68f0f"
MEMBERS, RETAINED = list("叶哉啄喬嘉圭"), list("快木納角")
PREP, FOLDER = F / "b205-prepared-v3", ROOT / "docs" / "n1-sources"
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import metadata, reused_changes, support_spelling, teachable_lexical_pair
from audit_n1_pilot import offered_keys


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def git(name):
    return subprocess.check_output(["git", "show", f"{BASE}:{name}"], cwd=ROOT)


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


def preserve(path, raw):
    if path.exists():
        assert path.read_bytes().replace(b"\r\n", b"\n") == raw.replace(b"\r\n", b"\n"), path
    else:
        path.write_bytes(raw)


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
destination = FOLDER / "batch-205-progress.json"
assert not destination.exists(), "Use a versioned revision for any later refresh"
selection = json.loads((PREP / "author-selection.json").read_bytes())
decisions = json.loads((PREP / "author-decisions.json").read_bytes())
preparation = json.loads((PREP / "receipt.json").read_bytes())
assert selection["baseCommit"] == selection["selectionBase"] == preparation["baseCommit"] == BASE
assert selection["members"] == MEMBERS
assert preparation["authorSelectionSha256"] == sha((PREP / "author-selection.json").read_bytes())
assert preparation["authorDecisionsSha256"] == sha((PREP / "author-decisions.json").read_bytes())
source = json.loads(git("docs/n1-sources/source-index.json"))
by_kanji = {row["kanji"]: row for row in source}
before = json.loads(git("manifest.json"))
current = json.loads((ROOT / "manifest.json").read_bytes())
pending = [row for row in source if row["statusAtFreeze"] == "pending"]
present = [row for row in pending if row["article"] in before["files"]]
absent = [row for row in pending if row["article"] not in before["files"]]
assert (len(source), len(pending), len(present), len(absent)) == (1232, 1228, 1049, 179)
levels = [metadata(ROOT, row["article"])["jlpt"] for row in present]
assert levels.count(1) == 1043 and levels.count(2) == 6
assert len(current["files"]) - len(before["files"]) == 19
for name in ("source-index.json", "baseline-word-candidates.json"):
    assert (FOLDER / name).read_bytes().replace(b"\r\n", b"\n") == git(
        "docs/n1-sources/" + name).replace(b"\r\n", b"\n")
for name, digest in preparation["draftFiles"].items():
    raw = (ROOT / name).read_bytes()
    assert sha(raw) == digest and sha(raw.replace(b"\r\n", b"\n")) == current["files"][name], name
packet = (PREP / "families.xml").read_bytes()
dictionary = json.loads((PREP / "lexical-selection.json").read_bytes())
assert sha(packet) == dictionary["xmlSha256"]
families = {e.findtext("ent_seq"): e for e in ET.fromstring(packet)}
assert list(families) == dictionary["entryIds"] and len(families) == 120
preserve(FOLDER / "batch-205-jmdict.xml", packet)
write(FOLDER / "batch-205-lexical-selection.json", dictionary)
preserve(FOLDER / "batch-205-stroke-evidence.json", (PREP / "stroke-evidence.json").read_bytes())
preserve(FOLDER / "batch-205-support-policy-original.json",
         (FOLDER / "batch-204-support-policy-original.json").read_bytes())

support, supplementary = [], []
for chosen in selection["selections"]:
    c, name = chosen["kanji"], chosen["article"]
    entry, meta = families[chosen["entryId"]], metadata(ROOT, name)
    k = next(e for e in entry.findall("k_ele") if e.findtext("keb") == chosen["spelling"])
    r = next(e for e in entry.findall("r_ele") if e.findtext("reb") == chosen["reading"])
    senses = [chosen["senseNumber"], *chosen.get("additionalSenseNumbers", [])]
    assert all(teachable_lexical_pair(entry, meta["word"], meta["reading"], n) for n in senses)
    assert not k.findall("ke_inf") and not r.findall("re_inf")
    row = {
        "kanji": c, "article": name, "newArticle": True, "primaryReading": meta["reading"],
        "entryIds": [chosen["entryId"]], "senseNumbers": senses, "senseNumber": senses[0],
        "priorityTags": [n.text for n in k.findall("ke_pri")],
        "readingPriorityTags": [n.text for n in r.findall("re_pri")],
        "spellingFlags": [], "readingFlags": [],
        "senseFlags": [n.text for n in entry.findall("sense")[senses[0] - 1].findall("misc")],
        "reason": chosen["reason"],
    }
    if not row["priorityTags"]:
        row["untaggedJustification"] = chosen["reason"]
    support.append(row)
    for other in meta["kanji"]:
        if other == c:
            continue
        assert other in RETAINED
        extra = copy.deepcopy(row)
        extra["kanji"] = other
        extra.pop("untaggedJustification", None)
        extra["reason"] = "Exact reciprocal support link; preserve the retained card's identity, level, full metadata and existing reading curation."
        supplementary.append(extra)
all_mappings = support + supplementary
assert len(support) == 7 and len(supplementary) == 5 and len(all_mappings) == 12
assert len({(r["kanji"], r["article"]) for r in all_mappings}) == 12
for row in all_mappings:
    name = row["article"]
    meta = metadata(ROOT, name)
    support_spelling(row, meta, (ROOT / name).read_text("utf-8"), row["kanji"],
                     [families[e] for e in row["entryIds"]])
    assert name not in before["files"] and "jlpt" not in meta

reused = []
reasons = {
    "快": "Add the exact 快哉 backlink and source identifier; preserve existing teaching and all metadata.",
    "木": "Add the two ボク supports 啄木 and 喬木. In the same table, move the verified 材木/ざいもく example from ボク to モク and link its unchanged primary article. All metadata remains unchanged.",
    "納": "Add 嘉納 to the ノウ row and common words, repair the obsolete no-linked-word claims, update the constituent note and source ID. Preserve quizOnyomi=[ナッ] and every other metadata field; the unadopted activation proposal remains explicitly separate.",
    "角": "Add the exact 圭角 backlink and source identifier; preserve existing teaching and all metadata.",
}
for c in RETAINED:
    name = f"kanji/{c}.md"
    old, new = git(name).decode().replace("\r\n", "\n"), (ROOT / name).read_text("utf-8")
    assert old.split("---", 2)[1] == new.split("---", 2)[1], name
    a, b = old.splitlines(keepends=True), new.splitlines(keepends=True)
    ops = [op for op in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes() if op[0] != "equal"]
    assert ops
    start_a, start_b = max(0, ops[0][1] - 1), max(0, ops[0][3] - 1)
    end_a, end_b = ops[-1][2], ops[-1][4]
    old_part, new_part = "".join(a[start_a:end_a]), "".join(b[start_b:end_b])
    while old.count(old_part) != 1 and start_a > 0 and start_b > 0:
        start_a -= 1
        start_b -= 1
        old_part, new_part = "".join(a[start_a:end_a]), "".join(b[start_b:end_b])
    row = {"article": name, "before": old_part, "after": new_part, "reason": reasons[c],
           "baseGitSha256": sha(git(name)), "draftNormalizedSha256": sha(new.encode())}
    reused_changes(old, new, [row])
    reused.append(row)

dispositions, projections, quiz, characters = [], [], {}, {}
for c in MEMBERS:
    chosen = selection["cards"][c]
    meta = metadata(ROOT, f"kanji/{c}.md")
    for kind, field, selected_field in (
        ("on", "onyomi", "quizOnyomi"), ("kun", "kunyomi", "quizKunyomi")
    ):
        assert meta[selected_field] == chosen[selected_field]
        for raw in meta[field]:
            selected = raw in meta[selected_field]
            row = {"kanji": c, "kind": kind, "reading": raw, "selected": selected}
            if selected:
                options = [s for s in selection["selections"]
                           if s["kanji"] == c and s["kind"] == kind and s["rawReading"] == raw]
                assert len(options) == 1
                example = options[0]
                row.update(article=example["article"], entryIds=[example["entryId"]],
                           reason=example["reason"])
            else:
                row.update(sourceOnly=True, entryIds=chosen["sourceOnlyEntryIds"][raw],
                           reason=chosen["sourceOnly"][raw])
            dispositions.append(row)
    projections.append({
        "kanji": c, "quizOnyomi": meta["quizOnyomi"], "quizKunyomi": meta["quizKunyomi"],
        "onKeys": offered_keys(meta["quizOnyomi"]), "kunKeys": offered_keys(meta["quizKunyomi"]),
    })
    quiz[c] = {"title": meta["title"], "distractors": meta["distractors"],
               "labels": [metadata(ROOT, f"kanji/{other}.md")["title"] for other in meta["distractors"]]}
    characters[c] = copy.deepcopy(chosen["characterSource"])
    characters[c]["readings"] = characters[c]["on"] + characters[c]["kun"]
    characters[c]["strokes"] = meta["strokes"]
assert len(dispositions) == 18 and sum(r["selected"] for r in dispositions) == 7
assert sum(len(r["onKeys"]) + len(r["kunKeys"]) for r in projections) == 6
membership = {"schemaVersion": 1, "batch": "205", "selectionBase": BASE, "baseCommit": BASE,
              "membership": MEMBERS,
              "members": [{"kanji": c, "sourceRow": by_kanji[c]["sourceRow"]} for c in MEMBERS]}
write(FOLDER / "batch-205-membership.json", membership)
word_rows = []
for name in sorted({r["article"] for r in support}):
    meta = metadata(ROOT, name)
    if meta.get("quiz_exclusions"):
        word_rows.append({"word": meta["word"], "exclude": meta["quiz_exclusions"]})
ledger = {
    "schemaVersion": 1, "batch": "205", "governingIssue": 60,
    "base": BASE, "baseCommit": BASE, "selectionBase": BASE,
    "members": MEMBERS, "membership": MEMBERS, "drafted": MEMBERS,
    "runtimePublished": False, "status": "local-draft-awaiting-independent-review",
    "selectionReason": selection["selectionReason"],
    "acceptedBaselineAccounting": {
        "sourceRows": 1232, "frozenAdditions": 1228, "preexistingSourceMembers": 4,
        "delivered": 1049, "n1": 1043, "preservedN2": 6,
        "remaining": 179, "remainingJoyo": 0, "remainingNameUse": 179,
    },
    "draftOnlyAccounting": {
        "newKanji": 6, "newWords": 7, "newStrokeFiles": 6,
        "manifestFiles": len(current["files"]),
        "runtimeAggregateFiles": sum(len(value) for value in current.values() if isinstance(value, dict)),
        "notYetDelivered": MEMBERS,
    },
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[r["kanji"], r["article"]] for r in all_mappings],
    "changedReusedPassages": reused,
    "dictionaryPackets": [{"selection": "batch-205-lexical-selection.json", "xml": "batch-205-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz,
    "wordQuizAudit": {
        "directExclusions": word_rows,
        "scope": "Direct context-free meaning overlaps. The two 叶 verbs retain distinct transitivity; 角 includes its ordinary figurative abrasiveness sense. 頑固 is not excluded merely for being another trait. No transitive exclusion clique is inferred.",
    },
    "kanjiQuizAudit": {
        "directExclusions": [{"kanji": c, "exclude": metadata(ROOT, f"kanji/{c}.md")["quiz_exclusions"]} for c in MEMBERS],
        "scope": "Character meanings and ordinary secondary senses, not universal compound substitutions. Native curated/fallback checks are separately bound.",
    },
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json",
        "dictionaryChecks": dictionary["inspection"], "characterEntries": characters,
        "readingSafetyAdditions": selection["readingSafetyAdditions"],
        "readingSafetyQualifications": selection["readingSafetyQualifications"],
        "reusedReadingSafetyAdditions": {},
        "supplementalWordReadings": selection["supplementalWordReadings"],
        "originalAuthorSelection": selection, "authorDecisions": decisions,
        "publisherObservations": json.loads((PREP / "publisher-observations.json").read_bytes()),
        "comparisonContext": json.loads((PREP / "comparison-context.json").read_bytes()),
        "preparation": {
            "receiptSha256": sha((PREP / "receipt.json").read_bytes()),
            "sourceIndexGitSha256": preparation["sourceIndexGitSha256"],
            "baselineCandidatesGitSha256": preparation["baselineCandidatesGitSha256"],
            "primaryArticlesScanned": preparation["wordsScanned"],
            "primaryIdentityHits": preparation["selectedFamilySurfacePrimaryHits"],
            "selectedFamilyBodyHits": preparation["selectedFamilyBodyHits"],
            "limits": "Exact identity/body scan and source binding, not whole-corpus linguistic approval.",
        },
        "formationNotes": {c: characters[c]["formation"] for c in MEMBERS},
        "senseBoundaries": [
            "叶える1208880 is transitive ichidan; 叶う1208870 is intransitive godan. Their two raw selected readings share one native かな stem representative.",
            "哉's archaic かな/や references do not license replacing modern kana particles. 快哉 uses カイ+サイ, unlike the explanatory 快なる哉/かいなるかな phrase.",
            "啄木1692880 is the bird sense. Two original metalinguistic examples are not attested rare bird collocations, a poet, braid or biwa-music use; news2 is not a frequency measurement.",
            "喬木 is botanical きょうぼく, not a transfer of 高木/こうぼく or the separate village-name reading. No universal numeric height cutoff is taught.",
            "嘉納's pleased acceptance is by a higher-status recipient. The existing 納 quiz curation remains unchanged; the former additive private overlay is not production evidence.",
            "圭角's literal gem edges and figurative abrasiveness reverse sense numbering between JMdict and Daijisen. The existing 角/かど article's ordinary figurative sense remains a direct comparison.",
            "The same retained 木 reading table gains two ボク supports and corrects 材木/ざいもく to the モク row using complete pinned1296660 and its existing article. No other historical-repair completion is claimed.",
        ],
    },
    "sourceRows": [by_kanji[c] for c in MEMBERS],
    "strokeEvidence": "batch-205-stroke-evidence.json",
    "policy": {
        "support": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7058679348",
        "priorityExtension": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7112026459",
        "review": "Three blind verified-family facets with serial review processes and tools; author checks are not independent acceptance.",
    },
    "reviewClosed": [], "published": [],
    "limits": [
        "Unpublished author draft, not independent review, rendered-reader acceptance, CI/ZIP/package delivery or native Android/phone/font certification.",
        "Three untagged support choices for 哉, 喬 and 圭 need row-specific independent acceptance.",
        "The original source proposal and failed native/rebind/preparation assertions remain preserved. The canonical retained-metadata safeguard was not changed to admit the optional 納 activation.",
        "勺 and 只 remain set aside with their previously observed native failures; no new membership, waiver or blocker resolution is claimed.",
        "Historical406 teaching drafts and the remaining historical reconciliation remain outside this batch's acceptance. The mission remains open.",
    ],
}
write(destination, ledger)
print(json.dumps({"batch": "205", "dictionaryFamilies": len(families),
                  "reciprocalPairs": len(all_mappings), "reusedArticles": len(reused),
                  "readingRows": len(dispositions), "selectedRawReadings": 7,
                  "nativeNewPromptKeys": 6, "retainedMetadataUnchanged": True,
                  "published": False}, ensure_ascii=False))
