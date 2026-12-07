"""Record B210's exact draft scope, lexical mappings and retained text deltas."""
from pathlib import Path
import difflib
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873"
MEMBERS = list("捷捺敦斐於")
PREP, DEST = F / "b210-prepared-v2", ROOT / "docs" / "n1-sources"
RETAINED = [f"kanji/{c}.md" for c in "敏押然正義名"] + [
    "words/惇厚.md", "words/速い.md", "words/押す.md"]
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import (
    activated_baseline_pairs, metadata, metadata_and_hint, reused_changes,
    support_spelling, teachable_lexical_pair,
)
from audit_n1_pilot import offered_keys

sha = lambda raw: hashlib.sha256(raw).hexdigest()


def path(name):
    return ROOT.joinpath(*name.split("/"))


def git(name):
    return subprocess.check_output(["git", "show", f"{BASE}:{name}"], cwd=ROOT)


def save(target, value):
    assert not target.exists(), target
    target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                      "utf-8", newline="\n")


def preserve(target, raw):
    assert not target.exists(), target
    target.write_bytes(raw)


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not (DEST / "batch-210-progress.json").exists()
initial = json.loads((F / "b210-draft-v1" / "selection.json").read_bytes())
decisions = json.loads((F / "b210-research-decisions.json").read_bytes())
source_raw = git("docs/n1-sources/source-index.json")
source = {row["kanji"]: row for row in json.loads(source_raw)}
before = json.loads(git("manifest.json"))
current_raw = (ROOT / "manifest.json").read_bytes()
current = json.loads(current_raw)
assert current["contentVersion"] == "3a0e90dc16ea15ec"
pending = [row for row in source.values() if row["statusAtFreeze"] == "pending"]
present = [row for row in pending if row["article"] in before["files"]]
assert len(source) == 1232 and len(pending) == 1228 and len(present) == 1076
levels = [metadata(ROOT, row["article"])["jlpt"] for row in present]
assert levels.count(1) == 1070 and levels.count(2) == 6
assert len(current["files"]) - len(before["files"]) == 14
for name in ("source-index.json", "baseline-word-candidates.json"):
    assert (DEST / name).read_text("utf-8") == git("docs/n1-sources/" + name).decode().replace("\r\n", "\n")
dictionary = json.loads((PREP / "lexical-selection.json").read_bytes())
packet = (PREP / "families.xml").read_bytes()
assert sha(packet) == dictionary["xmlSha256"]
families = {entry.findtext("ent_seq"): entry for entry in ET.fromstring(packet)}
assert list(families) == dictionary["entryIds"] and len(families) == 114


def mapping(c, chosen, spelling, reason, role):
    name = chosen["article"]
    meta, entry = metadata(ROOT, name), families[chosen["entryId"]]
    senses = [chosen["senseNumber"], *chosen["additionalSenseNumbers"]]
    assert meta["reading"] == chosen["reading"]
    assert chosen["newArticle"] == (name not in before["files"])
    assert all(teachable_lexical_pair(entry, spelling, meta["reading"], n) for n in senses)
    written = next(row for row in entry.findall("k_ele") if row.findtext("keb") == spelling)
    reading = next(row for row in entry.findall("r_ele") if row.findtext("reb") == meta["reading"])
    row = {
        "kanji": c, "article": name, "newArticle": chosen["newArticle"],
        "primaryReading": meta["reading"], "entryIds": [chosen["entryId"]],
        "senseNumbers": senses, "senseNumber": senses[0],
        "priorityTags": [v.text for v in written.findall("ke_pri")],
        "readingPriorityTags": [v.text for v in reading.findall("re_pri")],
        "spellingFlags": [v.text for v in written.findall("ke_inf")],
        "readingFlags": [v.text for v in reading.findall("re_inf")],
        "senseFlags": {str(n): [v.text for v in entry.findall("sense")[n-1].findall("misc")]
                       for n in senses},
        "editorialRole": role, "reason": reason,
    }
    if spelling != meta["word"]:
        row["spelling"] = spelling
    if role == "selected-primary-support":
        assert not row["spellingFlags"] and not row["readingFlags"]
        if not row["priorityTags"]:
            row["untaggedJustification"] = reason
    support_spelling(row, meta, path(name).read_text("utf-8"), c, [entry])
    return row


support, supplementary = [], []
for chosen in decisions["members"]:
    c, name = chosen["kanji"], chosen["article"]
    support.append(mapping(c, chosen, chosen["spelling"], chosen["rationale"], "selected-primary-support"))
    meta = metadata(ROOT, name)
    for other in meta["kanji"]:
        if other == c:
            continue
        assert f"kanji/{other}.md" in before["files"]
        supplementary.append(mapping(other, chosen, meta["word"],
            "Preserve or add the primary-spelling constituent's reciprocal link, using the same actual word identity and reading. No inherited metadata or curation changes.",
            "baseline-primary-spelling-constituent"))
rare = {"article": "words/速い.md", "entryId": "1404975", "senseNumber": 1,
        "additionalSenseNumbers": [], "reading": "はやい", "newArticle": False}
support.append(mapping("捷", rare, "捷い",
    "Qualified rare-spelling recognition only, under source-only はや.い. The existing 速い identity, easier level, metadata and primary spelling remain unchanged; early/premature senses restricted to 早い are not assigned to 捷い.",
    "supplementary-recognition-not-selected"))
pairs = support + supplementary
pair_set = {(row["kanji"], row["article"]) for row in pairs}
assert len(support) == 6 and len(supplementary) == 8 and len(pair_set) == len(pairs) == 14
assert len({row["article"] for row in support if row["newArticle"]}) == 4
for row in pairs:
    if row["newArticle"]:
        assert "jlpt" not in metadata(ROOT, row["article"])
    assert f"(../kanji/{row['kanji']}.md)" in path(row["article"]).read_text("utf-8")
    assert f"(../{row['article']})" in path(f"kanji/{row['kanji']}.md").read_text("utf-8")
activated = activated_baseline_pairs(before, MEMBERS, json.loads(git("docs/n1-sources/baseline-word-candidates.json")))
assert activated <= pair_set, activated - pair_set

reasons = {
    "kanji/敏.md": "Add 敏捷 to the ビン reading row and Common words, with its source identity.",
    "kanji/押.md": "Add the already-frozen オウ reading's 押捺 example and Common words link, with its source identity; no metadata/curation expansion.",
    "kanji/然.md": "Add literary 斐然 to the ゼン reading row and Common words, with its source identity.",
    "kanji/正.md": "Add the complete 正義の名において expression under セイ and Common words.",
    "kanji/義.md": "Add the complete expression under ギ and Common words, explicitly retaining its mixed-reading nature.",
    "kanji/名.md": "Add the complete expression under native な and Common words; do not make 名 an on-reading constituent.",
    "words/惇厚.md": "Add the 敦 backlink for the already recognized alternative spelling 敦厚, retaining the primary 惇厚 identity and existing Type cue.",
    "words/速い.md": "Extend the existing rare-spelling note to 捷い with a substantive 捷 backlink; preserve the 早い-only early/premature restriction.",
    "words/押す.md": "Explain the new one-way 押捺-to-押す seal-sense acceptance without changing the existing general push clue or metadata.",
}
reused, retained_state = [], {}
for name in RETAINED:
    old, new = git(name).decode().replace("\r\n", "\n"), path(name).read_text("utf-8")
    a, b = old.splitlines(keepends=True), new.splitlines(keepends=True)
    operations = [op for op in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes() if op[0] != "equal"]
    assert operations
    start_a, start_b = max(0, operations[0][1]-1), max(0, operations[0][3]-1)
    end_a, end_b = operations[-1][2], operations[-1][4]
    old_part, new_part = "".join(a[start_a:end_a]), "".join(b[start_b:end_b])
    while old.count(old_part) != 1 and start_a and start_b:
        start_a -= 1
        start_b -= 1
        old_part, new_part = "".join(a[start_a:end_a]), "".join(b[start_b:end_b])
    assert metadata_and_hint(old) == metadata_and_hint(new), name
    row = {"article": name, "before": old_part, "after": new_part, "reason": reasons[name],
           "baseGitSha256": sha(git(name)), "draftNormalizedSha256": sha(new.encode())}
    reused_changes(old, new, [row])
    reused.append(row)
    retained_state[name] = {"baseNormalizedSha256": sha(old.encode()),
                           "draftNormalizedSha256": sha(new.encode()), "metadataAndHintsUnchanged": True}

source_only_ids = {
    ("捷", "ソウ"): [], ("捷", "はや.い"): ["1404975"],
    ("捺", "ダツ"): [], ("捺", "さ.す"): [], ("捺", "お.す"): ["1180470"],
    ("敦", "タイ"): [], ("敦", "ダン"): [], ("敦", "チョウ"): [], ("敦", "あつ.い"): [],
    ("斐", "イ"): ["1280250"],
    ("於", "オ"): [], ("於", "ヨ"): [], ("於", "お.ける"): ["1009560"],
    ("於", "ああ"): ["1565440", "2085080"], ("於", "より"): [],
}
dispositions, projections, quiz, characters = [], [], {}, {}
observations = json.loads((PREP / "publisher-observations.json").read_bytes())
for c in MEMBERS:
    meta = metadata(ROOT, f"kanji/{c}.md")
    assert all(meta[key] == source[c]["metadata"][key]
               for key in ("kanji", "strokes", "radical", "radicalNumber", "onyomi", "kunyomi"))
    table = path(f"kanji/{c}.md").read_text("utf-8").split("## Readings\n", 1)[1].split("## Common words", 1)[0]
    for kind, field, selected_field in (("on", "onyomi", "quizOnyomi"), ("kun", "kunyomi", "quizKunyomi")):
        for raw in meta[field]:
            selected = raw in meta[selected_field]
            row = {"kanji": c, "kind": kind, "reading": raw, "selected": selected}
            if selected:
                chosen, = [r for r in decisions["members"] if
                           (r["kanji"], r["kind"], r["sourceReading"]) == (c, kind, raw)]
                row.update(article=chosen["article"], entryIds=[chosen["entryId"]], reason=chosen["rationale"])
            else:
                line, = [s for s in table.splitlines() if s.startswith(f"| {raw} |")]
                row.update(sourceOnly=True, entryIds=source_only_ids[(c, raw)],
                           reason=line.split("|", 3)[3].strip().removesuffix("|").strip())
            assert set(row["entryIds"]) <= families.keys(), (c, raw, set(row["entryIds"]) - families.keys())
            dispositions.append(row)
    projections.append({"kanji": c, "quizOnyomi": meta["quizOnyomi"], "quizKunyomi": meta["quizKunyomi"],
                        "onKeys": offered_keys(meta["quizOnyomi"]), "kunKeys": offered_keys(meta["quizKunyomi"])})
    quiz[c] = {"title": meta["title"], "distractors": meta["distractors"],
               "labels": [metadata(ROOT, f"kanji/{v}.md")["title"] for v in meta["distractors"]]}
    characters[c] = {**observations["characters"][c], "on": meta["onyomi"], "kun": meta["kunyomi"],
                     "readings": meta["onyomi"] + meta["kunyomi"], "strokes": meta["strokes"],
                     "readingInventorySource": "Frozen KANJIDIC2 arrays; publisher differences and supplemental recognition remain qualified."}
assert len(dispositions) == 20 and sum(row["selected"] for row in dispositions) == 5
word_cases = json.loads((F / "b210-word-cases-v1.json").read_bytes())
kanji_cases = json.loads((F / "b210-kanji-cases-v1.json").read_bytes())
word_guards = [{"word": word, "exclude": peers} for word, peers in word_cases["directGuards"].items()]
kanji_guards = [{"kanji": c, "exclude": peers} for c, peers in kanji_cases["directGuards"].items()]
for row in word_guards:
    assert row["exclude"] == metadata(ROOT, f"words/{row['word']}.md")["quiz_exclusions"]
for row in kanji_guards:
    assert row["exclude"] == metadata(ROOT, f"kanji/{row['kanji']}.md")["quiz_exclusions"]
paths = {f"kanji/{c}.md" for c in MEMBERS} | {f"strokes/{c}.json" for c in MEMBERS}
paths |= {row["article"] for row in support} | set(RETAINED)
assert len(paths) == 23
for name in paths:
    assert sha(path(name).read_bytes().replace(b"\r\n", b"\n")) == current["files"][name], name
membership = {"schemaVersion": 1, "batch": "210", "selectionBase": BASE, "baseCommit": BASE,
              "membership": MEMBERS, "members": [{"kanji": c, "sourceRow": source[c]["sourceRow"]} for c in MEMBERS]}
ledger = {
    "schemaVersion": 1, "batch": "210", "governingIssue": 60,
    "base": BASE, "baseCommit": BASE, "selectionBase": BASE,
    "members": MEMBERS, "membership": MEMBERS, "drafted": MEMBERS,
    "runtimePublished": False, "status": "local-draft-awaiting-independent-review",
    "selectionReason": "Five next-window name-use rows, four new words and genuine existing identity 惇厚; no out-of-roster constituents or duplicate 敦厚 article.",
    "acceptedBaselineAccounting": {"sourceRows": 1232, "frozenAdditions": 1228,
        "preexistingSourceMembers": 4, "delivered": 1076, "n1": 1070, "preservedN2": 6,
        "remaining": 152, "remainingJoyo": 0, "remainingNameUse": 152},
    "draftOnlyAccounting": {"newKanji": 5, "newWords": 4, "reusedPrimaryWords": 1,
        "supplementaryReusedWords": 1, "changedRetainedWordArticles": 3,
        "newStrokeFiles": 5, "manifestFiles": len(current["files"]),
        "runtimeAggregateFiles": sum(len(v) for v in current.values() if isinstance(v, dict)),
        "notYetDelivered": MEMBERS},
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[r["kanji"], r["article"]] for r in pairs],
    "reciprocalPairScope": "Fourteen pairs across all six mapped articles: primary 捷/敏捷, 捺/押捺, 敦/敦厚 in retained 惇厚, 斐/斐然 and 於/the complete expression; eight baseline primary-spelling constituent pairs (including unchanged 惇/厚 to 惇厚); and qualified rare 捷/速い recognition. Audit primary/supplementary lists classify member ownership, not editorial priority.",
    "activatedBaselinePairs": [list(pair) for pair in sorted(activated)],
    "changedReusedPassages": reused,
    "dictionaryPackets": [{"selection": "batch-210-lexical-selection.json", "xml": "batch-210-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz,
    "wordQuizAudit": {"directExclusions": word_guards, "uniquePairCount": 19,
        "scope": "Nineteen explicit candidate direct pairs, not transitive cliques or a Type-acceptance guarantee."},
    "kanjiQuizAudit": {"directExclusions": kanji_guards, "uniquePairCount": 45,
        "scope": "Forty-five explicit candidate direct pairs; source and actual-label adjudication remains within independent review scope."},
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json", "dictionaryChecks": dictionary,
        "characterEntries": characters,
        "readingSafetyAdditions": {"捷": ["かつ"], "捺": [], "敦": [], "斐": ["あや"], "於": ["う", "ここに"]},
        "readingSafetyQualifications": "Supplemental character keys protect diagnostics only. They are not inserted into frozen arrays or selected practice; 於う is the normalized Jitsu ウ.",
        "reusedReadingSafetyAdditions": {}, "supplementalWordReadings": {},
        "publisherObservations": observations,
        "research": json.loads((F / "b210-research" / "baseline.json").read_bytes()),
        "comparisonContext": json.loads((F / "b210-context" / "receipt.json").read_bytes()),
        "supplementalContext": json.loads((F / "b210-context-supplement" / "receipt.json").read_bytes()),
        "sourceCompletion": json.loads((F / "b210-source-completion-v1" / "receipt.json").read_bytes()),
        "inspection": dictionary["inspection"],
        "initialResearchDecisions": decisions,
        "sourceIndexGitSha256": sha(source_raw),
        "baselineCandidatesGitSha256": sha(git("docs/n1-sources/baseline-word-candidates.json")),
    },
    "sourceRows": [source[c] for c in MEMBERS], "strokeEvidence": "batch-210-stroke-evidence.json",
    "policy": {
        "support": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7058679348",
        "priorityExtension": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7112026459",
        "review": "Three blind verified-family facets with serial visible App reviewers. Author diagnostics and judgments are not independent acceptance.",
    },
    "reviewClosed": [], "published": [],
    "limits": [
        "Unpublished author draft; its five cards do not yet count as delivery.",
        "The unflagged complete 正義の名に於て entry does not prove that the kanji spelling is frequent or waive the rare-spelling policy. This exact whole-entry/short-form distinction remains an explicit independent review question.",
        "斐然 has one attested expression and one explicitly labeled study/mention example, not two independently attested collocations.",
        "Type clue completeness for 敏捷 and 斐然 remains under author and independent review. Meaning exclusions alone do not repair a Type ambiguity.",
        "The existing 惇厚 model, Start with 惇 cue and other retained metadata/hints are unchanged. 敦厚 recognition is not a new Type alias.",
        "Native diagnostics, full reverse-pool checks, desktop/mobile inspection and final author rubric are not established by this ledger creation.",
        "No app/UI/importer/database/scheduler/Android/phone/font certification. Android font work remains after N1 content completion.",
    ],
}
preserve(DEST / "batch-210-jmdict.xml", packet)
save(DEST / "batch-210-lexical-selection.json", {"schemaVersion": 1, "batch": "210", **dictionary})
save(DEST / "batch-210-stroke-evidence.json", {"baseCommit": BASE, "strokes": initial["strokes"]})
preserve(DEST / "batch-210-support-policy-original.json", (DEST / "batch-209-support-policy-original.json").read_bytes())
save(DEST / "batch-210-membership.json", membership)
save(DEST / "batch-210-progress.json", ledger)
save(F / "b210-ledger-creation.json", {
    "baseCommit": BASE, "manifestSha256": sha(current_raw), "contentVersion": current["contentVersion"],
    "articleAndStrokeHashes": {name: current["files"][name] for name in sorted(paths)},
    "retained": retained_state, "activatedBaselinePairs": ledger["activatedBaselinePairs"],
    "ledgerSha256": sha((DEST / "batch-210-progress.json").read_bytes()),
    "sourceFamilies": len(families), "requiredReciprocalPairs": len(pairs),
    "boundary": "Draft ledger only; no independent approval or runtime publication.",
})
print(json.dumps({"batch": 210, "families": len(families), "reciprocalPairs": len(pairs),
                  "activatedBaselinePairs": ledger["activatedBaselinePairs"], "retainedEdits": len(reused),
                  "selectedRawRows": 5, "sourceOnlyRows": 15, "contentVersion": current["contentVersion"],
                  "published": False}, ensure_ascii=False))
