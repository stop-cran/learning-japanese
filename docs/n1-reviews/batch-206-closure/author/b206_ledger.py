"""Record the exact unpublished B206 membership, sources, support and reading scope."""
from pathlib import Path
import copy
import difflib
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "12d2748770667f2a39a975d090d441b1b11e4733"
SELECTION_BASE = "20e595c19eafc868c33585278e17019ec2756234"
MEMBERS = list("奎嬉孟宏宥")
RETAINED = ["kanji/春.md", "kanji/壮.md", "words/うれしい.md"]
PREP, FOLDER = F / "b206-prepared-v1", ROOT / "docs" / "n1-sources"
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import metadata, reused_changes, support_spelling, teachable_lexical_pair
from audit_n1_pilot import offered_keys


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def git(name):
    return subprocess.check_output(["git", "show", f"{BASE}:{name}"], cwd=ROOT)


def write(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


def preserve(path, raw):
    assert not path.exists(), path
    path.write_bytes(raw)


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
destination = FOLDER / "batch-206-progress.json"
assert not destination.exists()
selection = json.loads((PREP / "author-selection-v2.json").read_bytes())
decisions = json.loads((PREP / "author-decisions.json").read_bytes())
preparation = json.loads((PREP / "receipt.json").read_bytes())
assert selection["baseCommit"] == preparation["baseCommit"] == BASE
assert selection["selectionBase"] == SELECTION_BASE and selection["members"] == MEMBERS
assert preparation["authorSelectionSha256"] == sha((PREP / "author-selection-v2.json").read_bytes())
assert preparation["authorDecisionsSha256"] == sha((PREP / "author-decisions.json").read_bytes())
source = json.loads(git("docs/n1-sources/source-index.json"))
by_kanji = {row["kanji"]: row for row in source}
before = json.loads(git("manifest.json"))
current = json.loads((ROOT / "manifest.json").read_bytes())
pending = [row for row in source if row["statusAtFreeze"] == "pending"]
present = [row for row in pending if row["article"] in before["files"]]
absent = [row for row in pending if row["article"] not in before["files"]]
assert (len(source), len(pending), len(present), len(absent)) == (1232, 1228, 1055, 173)
levels = [metadata(ROOT, row["article"])["jlpt"] for row in present]
assert levels.count(1) == 1049 and levels.count(2) == 6
assert len(current["files"]) - len(before["files"]) == 14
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
assert list(families) == dictionary["entryIds"] and len(families) == 89

support, supplementary = [], []
for chosen in selection["selections"]:
    c, name = chosen["kanji"], chosen["article"]
    entry, meta = families[chosen["entryId"]], metadata(ROOT, name)
    spelling = chosen["spelling"]
    k = next(e for e in entry.findall("k_ele") if e.findtext("keb") == spelling)
    r = next(e for e in entry.findall("r_ele") if e.findtext("reb") == chosen["reading"])
    senses = [chosen["senseNumber"], *chosen.get("additionalSenseNumbers", [])]
    assert all(teachable_lexical_pair(entry, spelling, meta["reading"], n) for n in senses)
    assert not k.findall("ke_inf") and not r.findall("re_inf")
    row = {
        "kanji": c, "article": name, "newArticle": not chosen.get("reuse", False),
        "primaryReading": meta["reading"], "entryIds": [chosen["entryId"]],
        "senseNumbers": senses, "senseNumber": senses[0],
        "priorityTags": [n.text for n in k.findall("ke_pri")],
        "readingPriorityTags": [n.text for n in r.findall("re_pri")],
        "spellingFlags": [], "readingFlags": [],
        "senseFlags": [n.text for n in entry.findall("sense")[senses[0] - 1].findall("misc")],
        "reason": chosen["reason"],
    }
    if chosen.get("reuse"):
        row["spelling"] = spelling
    if not row["priorityTags"]:
        row["untaggedJustification"] = chosen["reason"]
    support.append(row)
    for other in meta["kanji"]:
        if other == c:
            continue
        assert f"kanji/{other}.md" in RETAINED
        extra = copy.deepcopy(row)
        extra["kanji"] = other
        extra.pop("untaggedJustification", None)
        extra["reason"] = "Exact reciprocal support link; preserve retained identity, level, full metadata and existing reading curation."
        supplementary.append(extra)
all_mappings = support + supplementary
assert len(support) == 5 and len(supplementary) == 2 and len(all_mappings) == 7
assert len({(r["kanji"], r["article"]) for r in all_mappings}) == 7
for row in all_mappings:
    name = row["article"]
    meta = metadata(ROOT, name)
    support_spelling(row, meta, (ROOT / name).read_text("utf-8"), row["kanji"],
                     [families[e] for e in row["entryIds"]])
    assert row["newArticle"] == (name not in before["files"])
    if row["newArticle"]:
        assert "jlpt" not in meta
    else:
        assert name == "words/うれしい.md" and meta["jlpt"] == 4 and meta["kanji"] == []

reused = []
reasons = {
    "kanji/春.md": "Add the exact孟春/もうしゅん support to theシュン row and common words plus its dictionary ID. Preserve all earlier prose, metadata and N4 level.",
    "kanji/壮.md": "Add the exact宏壮/こうそう support to theソウ row and common words plus its dictionary ID. Preserve all earlier prose and metadata.",
    "words/うれしい.md": "Link the qualified嬉しい spelling, allocate嬉 toうれ and kanaしい explicitly, and cite the selected senses/publisher. Preserve kana identity, N4 level, empty kanji array, original exclusions and other teaching.",
}
for name in RETAINED:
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
    row = {"article": name, "before": old_part, "after": new_part, "reason": reasons[name],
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
    characters[c].update(
        on=meta["onyomi"], kun=meta["kunyomi"],
        readings=meta["onyomi"] + meta["kunyomi"], strokes=meta["strokes"],
        readingInventorySource="These on/kun arrays are frozen KANJIDIC2 metadata, not a claim that the linked publisher lists every reading. Individual publisher qualifications are in readingDispositions and the observations.",
    )
assert len(dispositions) == 14 and sum(r["selected"] for r in dispositions) == 5
assert sum(len(r["onKeys"]) + len(r["kunKeys"]) for r in projections) == 5
membership = {"schemaVersion": 1, "batch": "206", "selectionBase": SELECTION_BASE,
              "baseCommit": BASE, "membership": MEMBERS,
              "members": [{"kanji": c, "sourceRow": by_kanji[c]["sourceRow"]} for c in MEMBERS]}
word_rows = [{"word": word, "exclude": row["pairs"]}
             for word, row in decisions["wordGuards"].items() if isinstance(row, dict)]
assert len(word_rows) == 4 and sum(len(r["exclude"]) for r in word_rows) == 22
old_identity = json.loads((F / "b206-preselection" / "receipt.json").read_bytes())
replacement_identity = json.loads((F / "b206-research" / "seasonal-context" / "inventory.json").read_bytes())
ledger = {
    "schemaVersion": 1, "batch": "206", "governingIssue": 60,
    "base": BASE, "baseCommit": BASE, "selectionBase": SELECTION_BASE,
    "members": MEMBERS, "membership": MEMBERS, "drafted": MEMBERS,
    "runtimePublished": False, "status": "local-draft-awaiting-independent-review",
    "selectionReason": selection["selectionReason"],
    "acceptedBaselineAccounting": {
        "sourceRows": 1232, "frozenAdditions": 1228, "preexistingSourceMembers": 4,
        "delivered": 1055, "n1": 1049, "preservedN2": 6,
        "remaining": 173, "remainingJoyo": 0, "remainingNameUse": 173,
    },
    "draftOnlyAccounting": {
        "newKanji": 5, "newWords": 4, "reusedWords": 1, "newStrokeFiles": 5,
        "manifestFiles": len(current["files"]),
        "runtimeAggregateFiles": sum(len(value) for value in current.values() if isinstance(value, dict)),
        "notYetDelivered": MEMBERS,
    },
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[r["kanji"], r["article"]] for r in all_mappings],
    "changedReusedPassages": reused,
    "dictionaryPackets": [{"selection": "batch-206-lexical-selection.json", "xml": "batch-206-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz,
    "wordQuizAudit": {
        "directExclusions": word_rows,
        "scope": decisions["wordGuards"],
    },
    "kanjiQuizAudit": {
        "directExclusions": [{"kanji": c, "exclude": metadata(ROOT, f"kanji/{c}.md")["quiz_exclusions"]} for c in MEMBERS],
        "scope": decisions["kanjiGuards"],
    },
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json",
        "dictionaryChecks": dictionary["inspection"], "characterEntries": characters,
        "readingSafetyAdditions": selection["readingSafetyAdditions"],
        "readingSafetyQualifications": selection["readingSafetyQualifications"],
        "reusedReadingSafetyAdditions": {},
        "supplementalWordReadings": {},
        "originalAuthorSelection": json.loads((PREP / "author-selection.json").read_bytes()),
        "revisedAuthorSelection": selection, "authorDecisions": decisions,
        "publisherObservations": json.loads((PREP / "publisher-observations.json").read_bytes()),
        "incomingSourceAddendum": json.loads((PREP / "incoming-source-addendum.json").read_bytes()),
        "replacementSourceAddendum": json.loads((PREP / "replacement-source-addendum.json").read_bytes()),
        "comparisonContext": json.loads((PREP / "comparison-context.json").read_bytes()),
        "preparation": {
            "receiptSha256": sha((PREP / "receipt.json").read_bytes()),
            "sourceIndexGitSha256": preparation["sourceIndexGitSha256"],
            "baselineCandidatesGitSha256": preparation["baselineCandidatesGitSha256"],
            "primaryArticlesScanned": 5808,
            "primaryIdentityHits": old_identity["selectedFamilyPrimaryHits"],
            "originalSelectionBodyHitArticles": old_identity["selectedFamilyBodyHitArticles"],
            "replacementIdentityAndBodySearch": replacement_identity,
            "nativePreselection": preparation["nativePreselection"],
            "limits": "Exact identity/body/source bindings and private finite probes, not whole-corpus linguistic approval or installed native gates.",
        },
        "formationNotes": {c: characters[c]["formation"] for c in MEMBERS},
        "senseBoundaries": decisions["selectionRulings"],
    },
    "sourceRows": [by_kanji[c] for c in MEMBERS],
    "strokeEvidence": "batch-206-stroke-evidence.json",
    "policy": {
        "support": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7058679348",
        "priorityExtension": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7112026459",
        "review": "Three blind verified-family facets with serial review processes and tools. Author checks and coordinator diagnostics are not independent acceptance.",
    },
    "reviewClosed": [], "published": [],
    "limits": decisions["limits"],
}
preserve(FOLDER / "batch-206-jmdict.xml", packet)
write(FOLDER / "batch-206-lexical-selection.json", dictionary)
preserve(FOLDER / "batch-206-stroke-evidence.json", (PREP / "stroke-evidence.json").read_bytes())
preserve(FOLDER / "batch-206-support-policy-original.json",
         (FOLDER / "batch-205-support-policy-original.json").read_bytes())
write(FOLDER / "batch-206-membership.json", membership)
write(destination, ledger)
print(json.dumps({"batch": "206", "dictionaryFamilies": len(families),
                  "reciprocalPairs": len(all_mappings), "reusedArticles": len(reused),
                  "readingRows": len(dispositions), "selectedRawReadings": 5,
                  "nativeNewPromptKeys": 5, "retainedMetadataUnchanged": True,
                  "published": False}, ensure_ascii=False))
