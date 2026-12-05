"""Reconcile the unpublished primary-support revision without rewriting its evidence."""
from datetime import datetime, timezone
from pathlib import Path
import copy
import difflib
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET

root, files = Path.cwd(), Path(__file__).parent
folder = root / "docs" / "n1-sources"
path = folder / "batch-202-progress.json"
original = path.read_bytes()
ledger = json.loads(original)
base = ledger["baseCommit"]
assert base == "301651e1f6b8dc9adce43fab0da206a3ec9a9089"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == base
assert "supportRevision" not in ledger
sys.path.insert(0, str(root / "tools"))
from audit_n1_batch import metadata, support_spelling, lexical_pair
from audit_n1_pilot import offered_keys
from extract_n1_jmdict import extract, pinned_hash


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def git(name):
    return subprocess.check_output(["git", "show", f"{base}:{name}"])


def normalized(name):
    return root.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")


def save(path, record):
    path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


old_word = "如露亦如電"
word = "心頭を滅却すれば火も亦涼し"
reading = "しんとうをめっきゃくすればひもまたすずし"
article = f"words/{word}.md"
assert not (root / "words" / f"{old_word}.md").exists()
for char in "如露電":
    assert normalized(f"kanji/{char}.md") == git(f"kanji/{char}.md").replace(b"\r\n", b"\n")
before = files / "b202-before-support-revision"
before.mkdir(exist_ok=False)
(before / "batch-202-progress.json").write_bytes(original)
for name in ("b202_readability.py", "b202_semantic_labels.py", "b202_author_diagnostics.py"):
    (before / name).write_bytes((files / name).read_bytes())

packets = []
families = {}
for item in ledger["dictionaryPackets"]:
    for entry in ET.fromstring((folder / item["xml"]).read_bytes()):
        eid = entry.findtext("ent_seq")
        assert eid not in families
        families[eid] = entry
for label, count, scope in (
    ("label-followup", 3, "Complete 寺院/神宮/着々 families read; selected guards concern actual broad quiz labels, not unrestricted synonyms."),
    ("proverb-alternative", 2, "Complete を and no-を proverb families read independently; spelling variants, restrictions, flags and priority lists inspected."),
    ("proverb-composition", 4, "Complete 心頭/心頭滅却/滅却/涼しい families read; keep every sense-local and spelling-local flag separate from the proverb."),
):
    source = files / "b202-research" / label
    raw = (source / "families.xml").read_bytes()
    selection = json.loads((source / "selection.json").read_bytes())
    entries = list(ET.fromstring(raw))
    ids = [entry.findtext("ent_seq") for entry in entries]
    assert len(entries) == count and ids == selection["entryIds"]
    if "xmlSha256" in selection:
        assert sha(raw) == selection["xmlSha256"]
    else:
        assert label == "proverb-alternative"
        verified = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
                           pinned_hash("continuation-20261201"), ids)
        assert raw == verified
        selection["xmlSha256"] = sha(raw)
        selection["xmlHashAddedAfterCanonicalReextraction"] = True
    for entry in entries:
        eid = entry.findtext("ent_seq")
        assert eid not in families
        families[eid] = entry
    stem = "batch-202-" + label
    assert not (folder / (stem + ".json")).exists()
    assert not (folder / (stem + ".xml")).exists()
    (folder / (stem + ".xml")).write_bytes(raw)
    selection["inspection"] = {
        "completeFamiliesRead": count, "knownCompleteFamiliesRead": ids,
        "pendingEntryIds": [], "scope": scope,
    }
    save(folder / (stem + ".json"), selection)
    packets.append({"selection": stem + ".json", "xml": stem + ".xml"})
ledger["dictionaryPackets"].extend(packets)
assert len(families) == 41

entry = families["2850822"]
written = next(row for row in entry.findall("k_ele") if row.findtext("keb") == word)
spoken = next(row for row in entry.findall("r_ele") if row.findtext("reb") == reading)
sense, = entry.findall("sense")
assert lexical_pair(entry, word, reading)
assert not any(written.findall(tag) for tag in ("ke_inf", "ke_pri"))
assert not any(spoken.findall(tag) for tag in ("re_inf", "re_pri", "re_restr"))
assert not any(sense.findall(tag) for tag in ("stagk", "stagr"))
assert [item.text for item in sense.findall("misc")] == ["proverb"]
replacement = {
    "kanji": "亦", "article": article, "newArticle": True, "primaryReading": reading,
    "entryIds": ["2850822"], "senseNumbers": [1], "senseNumber": 1,
    "priorityTags": [], "readingPriorityTags": [], "spellingFlags": [], "readingFlags": [],
    "senseFlags": ["proverb"],
    "untaggedJustification": "The unflagged, unrestricted 亦 spelling in this separately listed proverb supplies the frozen また reading. The exact headed Digital Daijisen entry corroborates the complete を-form and its mental-detachment meaning. All six co-constituents already have cards. Teach quoted recognition with an explicit figurative fire boundary, not a modern-frequency claim, personal names, or free replacement of everyday kana. The rare spelling flag in the separate また family1524930 is not transferred to2850822; the no-を proverb2850985 remains a distinct family.",
}
old_mapping = copy.deepcopy(next(row for row in ledger["supportMappings"]
                                if row["kanji"] == "亦" and row["newArticle"]))
ledger["supportMappings"] = [
    replacement if row["kanji"] == "亦" and row["newArticle"] else row
    for row in ledger["supportMappings"]
]
supplementary = [row for row in ledger["supplementaryMappings"] if row["kanji"] not in "如露電"]
added = []
for char in "心頭滅却火涼":
    row = {key: copy.deepcopy(value) for key, value in replacement.items()
           if key != "untaggedJustification"}
    row["kanji"] = char
    added.append(row)
ledger["supplementaryMappings"] = supplementary[:2] + added + supplementary[2:]
mappings = ledger["supportMappings"] + ledger["supplementaryMappings"]
ledger["requiredReciprocalPairs"] = [[row["kanji"], row["article"]] for row in mappings]
assert len(mappings) == len({tuple(pair) for pair in ledger["requiredReciprocalPairs"]}) == 17
assert metadata(root, article)["kanji"] == list("心頭滅却火亦涼")
for row in mappings:
    meta = metadata(root, row["article"])
    text = normalized(row["article"]).decode("utf-8")
    support_spelling(row, meta, text, row["kanji"], [families[eid] for eid in row["entryIds"]])
    assert meta["reading"] == row["primaryReading"]
    assert f"../words/{row['article'][6:]}" in normalized(f"kanji/{row['kanji']}.md").decode("utf-8")
    assert not row["newArticle"] or "jlpt" not in meta

reused = []
paths = [f"kanji/{char}.md" for char in "一宮心頭滅却火涼通渡"] + ["words/これ.md", "words/また.md"]
for name in paths:
    old, new = git(name).decode("utf-8").replace("\r\n", "\n"), normalized(name).decode("utf-8")
    assert old.split("---", 2)[1] == new.split("---", 2)[1]
    a, b = old.splitlines(keepends=True), new.splitlines(keepends=True)
    changes = [op for op in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes() if op[0] != "equal"]
    assert changes
    start_a, start_b = changes[0][1] - 1, changes[0][3] - 1
    end_a, end_b = changes[-1][2], changes[-1][4]
    assert min(start_a, start_b) >= 0
    old_part, new_part = "".join(a[start_a:end_a]), "".join(b[start_b:end_b])
    while old.count(old_part) != 1 and min(start_a, start_b) > 0:
        start_a -= 1
        start_b -= 1
        old_part, new_part = "".join(a[start_a:end_a]), "".join(b[start_b:end_b])
    assert old.count(old_part) == 1 and old.replace(old_part, new_part, 1) == new
    reused.append({
        "article": name, "before": old_part, "after": new_part,
        "reason": "Bounded reciprocal support/recognition link and its source reference; preserve every normalized front-matter byte.",
        "baseGitSha256": sha(git(name)), "draftNormalizedSha256": sha(new.encode()),
    })
reused += [row for row in ledger["changedReusedPassages"] if row["article"] == "kanji/布.md"]
assert len({row["article"] for row in reused}) == 13
ledger["changedReusedPassages"] = reused
for row in ledger["readingDispositions"]:
    if row["kanji"] != "亦":
        continue
    if row["reading"] == "ヤク":
        row.update(selected=False, sourceOnly=True,
                   reason="Retained recognition example 如露亦如電: にょ + ろ + やく + にょ + でん, verified by Nikkoku and pinned family2413010. The standalone draft article was withdrawn, not published; this reading remains visible but is not selected for practice.")
        row.pop("article", None)
    elif row["reading"] == "また":
        row.update(selected=True, entryIds=["2850822", "1524930"], article=article,
                   reason="Selected unflagged proverb2850822 assigns また to 亦. Separately, everyday また family1524930 marks 亦 rare; preserve that scope without transferring the flag to the proverb.")
        row.pop("sourceOnly", None)
for row in ledger["curatedProjection"]:
    meta = metadata(root, f"kanji/{row['kanji']}.md")
    row.update(quizOnyomi=meta["quizOnyomi"], quizKunyomi=meta["quizKunyomi"],
               onKeys=offered_keys(meta["quizOnyomi"]), kunKeys=offered_keys(meta["quizKunyomi"]))
assert len(ledger["readingDispositions"]) == 22
assert sum(row["selected"] for row in ledger["readingDispositions"]) == 5

cases = json.loads((files / "b202-word-cases.json").read_bytes())
assert sum(len(values) for values in cases["directGuards"].values()) == 29
for word_id, guards in cases["directGuards"].items():
    assert metadata(root, f"words/{word_id}.md")["quiz_exclusions"] == guards
ledger["wordQuizAudit"].update(
    directExclusions=[{"word": key, "exclude": values} for key, values in cases["directGuards"].items()],
    expectedCases=29, additionalFullLabelReviewCases=cases["additionalFullLabelReviewCases"],
    literalCaseFileSha256=sha((files / "b202-word-cases.json").read_bytes()),
    nativeFullLabelRed="b202-native-guards/full-label-red/report.json",
    nativeFullLabelGreen="b202-native-guards/full-label-green/report.json",
    nativeFullLabelObservation="Twenty-four failure entries:128 affected partial-pool draws summarized in eight role/direction entries, plus16 full-corpus failures. All clear after the two literal guards; this older proof retains its own pre-replacement input hashes.",
)
sources = ledger["sources"]
sources["baselineReuse"]["亦"] = "Reuse the existing また article only for its rare-spelling recognition note. The separately listed proverb2850822 is new primary support; no-を family2850985 is not conflated with it."
sources["completeFamilyInspectionSummary"] = {
    "distinctCompleteFamiliesRead": 41, "entryIds": sorted(families, key=int),
    "scope": "Union of the five named complete-family packets; original29-family and three-guard records retain their historical scope. Not a claim that every121-family discovery capture was fully read.",
}
sources["sourcePublisherQualifications"] = [
    "All five current new support articles cite relevant actually inspected Digital Daijisen evidence, with the entry scope named accurately.",
    "心頭を滅却すれば火も亦涼し has the exact headed Daijisen proverb entry. It replaces the unpublished Nikkoku-only 如露亦如電 support; no publisher waiver or blanket precedent is inferred.",
    "亨通 is explicitly listed in Daijisen's 亨 character entry; the dedicated 字通 entry is additional lexical evidence, not relabelled as a dedicated Daijisen word entry.",
    "にわたって cites Daijisen's 渡る verb entry, senses5/7 for range/duration, not an invented standalone construction heading. Bunpro and Kanjipedia remain accurately attributed supplements.",
]
green_path = files / "b202-native-reading" / "guards-green" / "report.json"
green = json.loads(green_path.read_bytes())
assert green["exitCode"] == 0
ledger["reverseReadingRepair"].update(
    nativeGreen="b202-native-reading/guards-green/report.json",
    nativeGreenSha256=sha(green_path.read_bytes()),
    nativeGreenContentVersion=green["contentVersion"],
    limits="The preserved post-repair green samples1280 questions with zero wrong の options; it is bound to the recorded earlier contentVersion. The replacement and later integration need fresh gates. No arbitrary-pool or Android device claim.",
)
manifest = json.loads((root / "manifest.json").read_bytes())
assert len(manifest["files"]) == ledger["draftOnlyAccounting"]["fileMapEntries"] == 10190
assert not ledger["runtimePublished"] and not ledger["reviewClosed"] and not ledger["published"]
ledger["supportRevision"] = {
    "recordedAt": datetime.now(timezone.utc).isoformat(),
    "contentVersion": manifest["contentVersion"],
    "oldPrimaryMapping": old_mapping, "newPrimaryMapping": copy.deepcopy(replacement),
    "reason": "An ordinary source-compliant author selection, not an owner waiver. Preserve both frozen on-readings for recognition and select the supported kun reading.",
    "preservedUnpublishedDraft": "b202-document-round-1",
    "preservedLedger": "b202-before-support-revision/batch-202-progress.json",
    "preservedLedgerSha256": sha(original),
    "withdrawnReciprocalCards": list("如露電"),
    "withdrawnCardsEqualBase": True,
    "addedExistingConstituents": list("心頭滅却火涼"),
    "dictionaryIdentity": "2850822 contains both また/亦 spellings WITH を;2850985 is the separate WITHOUT-を family. Neither spelling has priority tags, restrictions or disqualifying flags.",
    "type": "Coarse kango grouping follows the Sino-Japanese bases 心頭 and 滅却, as existing formula cards may do; the prose explicitly calls it a mixed sentence rather than an all-on compound.",
    "nativeSelectionRed": "b202-native-proverb-reading/before-selection/report.json",
    "nativeSelectionGreen": "b202-native-proverb-reading/after-selection/report.json",
    "nativeSelectionScope": "Actual parser and selector:512 attempts per phase, On must be absent and Kun must ask また with four distinct choices;512 pre-change mismatches become0. This verifies the intended selection change, not a defect in the old valid ヤク reading.",
    "sourceObservations": [
        {"url": "https://kotobank.jp/word/心頭を滅却すれば火も亦涼し-538544",
         "publisher": "Digital Daijisen", "heading": "心頭を滅却すれば火も亦涼し",
         "observed": "Complete headed entry supplies the を-form's reading and mental-detachment meaning. Historical fire-story attribution is not independently established or taught. The learner article explicitly rejects physical fire protection."},
        {"url": "https://www.weblio.jp/content/涼しい", "publisher": "Digital Daijisen",
         "heading": "すずし・い【涼しい】", "shortMarker": "［文］すず・し［シク］",
         "observed": "The actual publisher section lists the literary form; the article attributes only that form and distinguishes modern 涼しい, not an invented kanji reading."},
        {"url": "https://kotobank.jp/word/渡る-665358", "publisher": "Digital Daijisen",
         "heading": "わた・る【渡る／渉る】", "senses": [5, 7],
         "observed": "Range sense5 permits 亘る and illustrates にわたって; duration sense7 illustrates にわたって and にわたる. The citation is scoped to the verb entry."},
    ],
}
ledger["limits"] = [
    "No B202 independent review, final replacement/integrated render acceptance, publication, CI, ZIP or indexed-delivery acceptance yet.",
    "Untagged selection reasons, whole-sentence type grouping and claim-specific source attribution await independent editorial review.",
    "Prior author proof versions remain historical. Final source, semantic-label, native and combined-main checks are still required.",
    "No native Android application, physical phone, font coverage or exhaustive linguistic certification.",
    "Full metadata preservation is not an assertion that every frozen reference reading is useful modern practice.",
]
save(path, ledger)
save(before / "inventory.json", {
    "files": [{"path": item.name, "sha256": sha(item.read_bytes()), "bytes": item.stat().st_size}
              for item in sorted(before.iterdir()) if item.is_file()],
    "scope": "Source/adapter inputs before this author revision; the former ten learner drafts are preserved in document round1.",
})
print(json.dumps({
    "contentVersion": manifest["contentVersion"], "dictionaryFamilies": len(families),
    "reciprocalPairs": len(mappings), "reusedArticles": len({row["article"] for row in reused}),
    "frozenReadings": 22, "selectedReadings": 5, "literalWordGuards": 29,
    "published": False,
}, ensure_ascii=False))
