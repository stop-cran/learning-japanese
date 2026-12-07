"""Reconcile the exact B210 correction scope and derived evidence in its ledger."""
from pathlib import Path
import difflib
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
INITIAL = "bb68643ca658ebbc8b895b06778a4246c76bdfed"
BASE = "5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873"
DEST, PREP = ROOT / "docs" / "n1-sources", F / "b210-prepared-v3"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import metadata, metadata_and_hint, reused_changes, support_spelling, teachable_lexical_pair


def path(name):
    return ROOT.joinpath(*name.split("/"))


def git(name, ref=BASE):
    return subprocess.check_output(["git", "show", f"{ref}:{name}"], cwd=ROOT)


def save(target, value):
    target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                      "utf-8", newline="\n")


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == INITIAL
ledger_path = DEST / "batch-210-progress.json"
old_ledger_raw = ledger_path.read_bytes()
ledger = json.loads(old_ledger_raw)
assert ledger == json.loads(git("docs/n1-sources/batch-210-progress.json", INITIAL))
current_raw = (ROOT / "manifest.json").read_bytes()
current = json.loads(current_raw)
assert current["contentVersion"] == "b5f9b62ef92b742c"
before = json.loads(git("manifest.json"))
dictionary = json.loads((PREP / "lexical-selection.json").read_bytes())
packet = (PREP / "families.xml").read_bytes()
assert sha(packet) == dictionary["xmlSha256"]
families = {e.findtext("ent_seq"): e for e in ET.fromstring(packet)}
assert len(families) == 120


def peer_mapping(c, word, eid, role, reason):
    name = f"words/{word}.md"
    meta, entry = metadata(ROOT, name), families[eid]
    assert name not in before["files"] and "jlpt" not in meta
    assert teachable_lexical_pair(entry, word, meta["reading"], 1)
    written = next(e for e in entry.findall("k_ele") if e.findtext("keb") == word)
    reading = next(e for e in entry.findall("r_ele") if e.findtext("reb") == meta["reading"])
    row = {
        "kanji": c, "article": name, "newArticle": True, "primaryReading": meta["reading"],
        "entryIds": [eid], "senseNumbers": [1], "senseNumber": 1,
        "priorityTags": [e.text for e in written.findall("ke_pri")],
        "readingPriorityTags": [e.text for e in reading.findall("re_pri")],
        "spellingFlags": [e.text for e in written.findall("ke_inf")],
        "readingFlags": [e.text for e in reading.findall("re_inf")],
        "senseFlags": {"1": [e.text for e in entry.find("sense").findall("misc")]},
        "editorialRole": role, "reason": reason,
    }
    assert not row["spellingFlags"] and not row["readingFlags"]
    if not row["priorityTags"]:
        row["untaggedJustification"] = reason
    support_spelling(row, meta, path(name).read_text("utf-8"), c, [entry])
    return row


seal_reason = (
    "C2-F1 and the real Type reproduction establish this exact untagged, unflagged lexeme as a valid "
    "answer to the seal-affixing clue. Add a genuine article with directional alternatives and direct "
    "Meaning guards; do not manufacture a procedural distinction or duplicate an orthographic alias. "
    "Tagged 押捺 remains 捺's selected primary supporting word; this row repairs the quiz rather than "
    "replacing that choice. Digital Daijisen supports the secondary resulting-impression sense separately "
    "from JMdict's action sense."
)
ledger["supportMappings"].append(peer_mapping("捺", "捺印", "1459700", "quiz-collision-repair", seal_reason))
for c, word, eid in (("押", "押印", "1180480"), ("印", "押印", "1180480"), ("印", "捺印", "1459700")):
    assert f"kanji/{c}.md" in before["files"]
    reason = seal_reason if word == "捺印" else (
        "Add the genuine tagged 押印 lexeme to repair the reproduced seal-clue Type collision. "
        "news2/nf32 belong to this exact spelling and reading; news2 is qualifying, not a frequency claim. "
        "Preserve the baseline constituent's metadata and add its reciprocal word link."
    )
    ledger["supplementaryMappings"].append(peer_mapping(
        c, word, eid, "baseline-constituent-of-quiz-collision-repair", reason))
pairs = ledger["supportMappings"] + ledger["supplementaryMappings"]
assert len(pairs) == len({(r["kanji"], r["article"]) for r in pairs}) == 18
new_words = sorted({r["article"] for r in pairs if r["newArticle"]})
assert len(new_words) == 6 and len({r["article"] for r in pairs}) == 8
for row in pairs:
    assert f"(../kanji/{row['kanji']}.md)" in path(row["article"]).read_text("utf-8")
    assert f"(../{row['article']})" in path(f"kanji/{row['kanji']}.md").read_text("utf-8")
ledger["requiredReciprocalPairs"] = [[r["kanji"], r["article"]] for r in pairs]
ledger["reciprocalPairScope"] = (
    "Eighteen exact pairs across all eight mapped articles, including retained 惇厚/速い and unchanged "
    "惇/厚 backlinks. Four added pairs cover the two genuine seal peers: 捺/捺印, 押/押印, 印/押印, 印/捺印. "
    "Primary/supplementary arrays classify batch-member ownership, not editorial priority."
)

reasons = {r["article"]: r["reason"] for r in ledger["changedReusedPassages"]}
reasons["kanji/押.md"] = "Add 押捺 and 押印 examples under the frozen オウ reading and Common words, with exact source identities; preserve metadata/curation."
reasons["kanji/印.md"] = "Add 押印 and 捺印 under the existing イン row and Common words, with exact source identities; preserve the easier N2 level and all metadata."
reasons["kanji/義.md"] += " Make the component note explicitly nonexhaustive after adding the full expression (C3-F2)."
reasons["words/押す.md"] = "Explain one-way seal-action acceptance by 押捺, 押印 and 捺印; give all three unfamiliar compounds kana (C3-F1), without changing the general push clue or metadata."
reasons["words/速い.md"] += " Add the Type-only 速 spelling cue after C2-F3; keep rare spellings as recognition, not duplicate identities."
reused, preserved = [], {}
for name, reason in reasons.items():
    old, new = git(name).decode().replace("\r\n", "\n"), path(name).read_text("utf-8")
    a, b = old.splitlines(keepends=True), new.splitlines(keepends=True)
    ops = [op for op in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes() if op[0] != "equal"]
    assert ops
    x, y = max(0, ops[0][1] - 1), max(0, ops[0][3] - 1)
    end_a, end_b = ops[-1][2], ops[-1][4]
    previous, after = "".join(a[x:end_a]), "".join(b[y:end_b])
    while old.count(previous) != 1 and x and y:
        x -= 1
        y -= 1
        previous, after = "".join(a[x:end_a]), "".join(b[y:end_b])
    row = {"article": name, "before": previous, "after": after, "reason": reason,
           "baseGitSha256": sha(git(name)), "draftNormalizedSha256": sha(new.encode())}
    old_meta, old_hints = metadata_and_hint(old)
    new_meta, new_hints = metadata_and_hint(new)
    assert old_meta == new_meta, name
    if name == "words/速い.md":
        assert old_hints == [] and new_hints == [("typing_hint", "速", False)]
        row["typingHintChange"] = {
            "before": None, "after": "速",
            "reason": "The actual Type prompt previously rejected 捷い/疾い/早い without a spelling boundary. The cue selects the model spelling without denying their documented speed overlap or changing the grader.",
        }
    else:
        assert old_hints == new_hints, name
    reused_changes(old, new, [row])
    reused.append(row)
    preserved[name] = {"metadataUnchanged": True, "hintChanged": old_hints != new_hints,
                       "baseNormalizedSha256": sha(old.encode()), "currentNormalizedSha256": sha(new.encode())}
assert len(reused) == 10
ledger["changedReusedPassages"] = reused
for kind, subject, expected_count in (("word", "word", 28), ("kanji", "kanji", 46)):
    cases = json.loads((F / f"b210-{kind}-cases-v2.json").read_bytes())
    guards = cases["directGuards"]
    pair_set = {tuple(sorted((word, other))) for word, others in guards.items() for other in others}
    assert len(pair_set) == cases["uniquePairCount"] == expected_count
    for word, others in guards.items():
        assert metadata(ROOT, f"{kind if kind == 'kanji' else 'words'}/{word}.md").get("quiz_exclusions", []) == others
    ledger[f"{kind}QuizAudit"] = {
        "directExclusions": [{subject: word, "exclude": others} for word, others in guards.items()],
        "uniquePairCount": expected_count, "scope": cases["scope"],
    }

ledger["status"] = "corrected-local-draft-awaiting-expanded-independent-review"
ledger["selectionReason"] = (
    "Five next-window name-use rows, four original new words, two genuine seal peers required by a reproduced "
    "Type collision, and retained 惇厚/速い identities. No new kanji membership, out-of-roster constituents, "
    "duplicate 敦厚 article or client/audit schema change."
)
ledger["draftOnlyAccounting"].update(
    newWords=6, manifestFiles=len(current["files"]),
    runtimeAggregateFiles=sum(len(v) for v in current.values() if isinstance(v, dict)))
ledger["sources"]["dictionaryChecks"] = dictionary
ledger["sources"]["publisherObservations"] = json.loads((PREP / "publisher-observations.json").read_bytes())
ledger["sources"]["inspection"] = dictionary["inspection"]
ledger["sources"]["reviewPeerSourceCaptures"] = {
    folder: json.loads((F / folder / "receipt.json").read_bytes())
    for folder in ("b210-peer-sources-v1", "b210-peer-comparisons-v2")
}
ledger["sources"]["reviewPeerDecisions"] = json.loads((F / "b210-peer-decisions-v1.json").read_bytes())
ledger["reviewCorrectionState"] = {
    "initialSnapshot": INITIAL,
    "C2-F1": "Implemented; positive/negative real Type checks pass. Expanded peer semantics and integration still require all three facets.",
    "C2-F2": "Implemented; the exact four-card real-core probe changed from 384/384 collisions to 0/384. Expanded 46-pair check pending.",
    "C2-F3": "Implemented; the real parser returns the 速 hint while the intentionally excluded spellings remain Wrong. No grader change.",
    "C3-F1": "Implemented; the unfamiliar compounds now each have kana in the retained 押す Type note. No JLPT level is assigned to the new words.",
    "C3-F2": "Implemented; 義's component note is explicitly nonexhaustive.",
    "policy": {
        "敏捷": "Original correctness reviewer accepted the untagged justification.",
        "斐然": "Accepted with the 生き甲斐/ateji-allocation caveat preserved in the original addendum.",
        "敦厚": "Accepted through the genuine retained identity and existing variant mechanism.",
        "於": "Accepted by the original correctness reviewer under the writer's bounded exact-whole-entry interpretation of B156 point 2; not an owner waiver. Shorter entries remain rare-marked; the model stays kana and no frequency claim is made. Reopen if the owner rules otherwise.",
    },
    "boundary": "The original reports and each addendum remain separately preserved. This ledger does not close the expanded independent review or count any card as delivered.",
}
ledger["limits"] = [
    "Corrected unpublished draft: five kanji, six new words, ten retained article deltas; no delivery is claimed.",
    "於's exact whole-entry policy interpretation is a bounded writer ruling, not an owner waiver or frequency evidence. Separate short forms remain rare-marked.",
    "斐然 retains one attested expression and one explicitly labeled study/mention example, not two attested collocations.",
    "The repeated seal-location requests are parallel teaching, not independent transfer evidence.",
    "The retained 惇厚 model and Start with 惇 cue are unchanged. Only retained 速い gains an explicitly recorded Type spelling hint.",
    "The 62-case native Type and 384-draw focused Meaning regression passed; expanded native/reverse evidence, corrected render inspection and three-facet review remain pending.",
    "No app/UI/importer/database/scheduler/Android/phone/font certification. Android font work remains after N1 completion.",
]
for name, expected in current["files"].items():
    if name in new_words or name in reasons or name in {f"kanji/{c}.md" for c in ledger["members"]}:
        assert sha(path(name).read_bytes().replace(b"\r\n", b"\n")) == expected
assert not ledger["published"] and not ledger["reviewClosed"] and not ledger["runtimePublished"]
(DEST / "batch-210-jmdict.xml").write_bytes(packet)
save(DEST / "batch-210-lexical-selection.json", {"schemaVersion": 1, "batch": "210", **dictionary})
save(ledger_path, ledger)
record = F / "b210-correction-ledger-receipt.json"
assert not record.exists()
save(record, {
    "initialSnapshot": INITIAL, "baseCommit": BASE,
    "initialLedgerSha256": sha(old_ledger_raw), "currentLedgerSha256": sha(ledger_path.read_bytes()),
    "manifestSha256": sha(current_raw), "contentVersion": current["contentVersion"],
    "sourceFamilies": len(families), "newWords": new_words, "reciprocalPairs": 18,
    "retained": preserved, "newKanji": 5, "retainedArticleEdits": len(reused),
    "kanjiMeaningPairs": 46, "wordMeaningPairs": 28,
    "status": "Corrected author draft; not integrated, independently accepted, or published.",
})
print(json.dumps({"families": len(families), "newWords": len(new_words), "reciprocalPairs": 18,
                  "retainedEdits": len(reused), "contentVersion": current["contentVersion"]}))
