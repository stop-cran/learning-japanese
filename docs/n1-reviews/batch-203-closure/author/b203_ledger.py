"""Bind the current unpublished B203 draft to its exact source and base."""
from pathlib import Path
import copy
import difflib
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "32498175e80dfa17a5c3846d5a3c058bcd053bcd"
MEMBERS = list("亮伊伍伶伽")
FOLDER, RESEARCH = ROOT / "docs" / "n1-sources", F / "b203-research"
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import metadata, support_spelling, teachable_lexical_pair
from audit_n1_pilot import offered_keys


def git(name):
    return subprocess.check_output(["git", "show", f"{BASE}:{name}"], cwd=ROOT)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


def preserve_copy(path, raw):
    if path.exists():
        assert path.read_bytes().replace(b"\r\n", b"\n") == raw.replace(b"\r\n", b"\n"), path
    else:
        path.write_bytes(raw)


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
destination = FOLDER / "batch-203-progress.json"
if destination.exists():
    assert sys.argv[1:] == ["refresh"], "Explicit draft-only refresh required"
    previous = json.loads(destination.read_bytes())
    assert previous["baseCommit"] == BASE and previous["membership"] == MEMBERS
    assert previous["status"] == "local-draft-awaiting-independent-review"
    assert not previous["reviewClosed"] and not previous["published"]
else:
    assert not sys.argv[1:]
source = json.loads((FOLDER / "source-index.json").read_bytes())
by_kanji = {row["kanji"]: row for row in source}
before = json.loads(git("manifest.json"))
current = json.loads((ROOT / "manifest.json").read_bytes())
selection = json.loads((RESEARCH / "author-selection.json").read_bytes())
assert selection["baseCommit"] == BASE and selection["members"] == MEMBERS
pending = [row for row in source if row["statusAtFreeze"] == "pending"]
present = [row for row in pending if row["article"] in before["files"]]
absent = [row for row in pending if row["article"] not in before["files"]]
assert (len(source), len(pending), len(present), len(absent)) == (1232, 1228, 1038, 190)
assert [row["kanji"] for row in absent[:5]] == MEMBERS
assert [row["sourceRow"] for row in absent[:5]] == [22, 28, 29, 35, 36]
assert all(int(row["metadata"]["grade"]) == 9 for row in absent)
for name in ("source-index.json", "baseline-word-candidates.json"):
    assert (FOLDER / name).read_bytes().replace(b"\r\n", b"\n") == git(
        "docs/n1-sources/" + name).replace(b"\r\n", b"\n")

packet = (RESEARCH / "author-packet" / "families.xml").read_bytes()
dictionary = json.loads((RESEARCH / "author-packet" / "selection.json").read_bytes())
families = {e.findtext("ent_seq"): e for e in ET.fromstring(packet)}
assert list(families) == dictionary["entryIds"] and len(families) == 84
assert sha(packet) == dictionary["xmlSha256"]
dictionary["inspection"] = {
    "completeFamiliesRead": 84,
    "knownCompleteFamiliesRead": list(families),
    "pendingEntryIds": [],
    "scope": "72 complete initial candidate families previously inspected; all12 additional families inspected in two contiguous complete ranges of additional-families-01.txt. Capturing other discovery candidates is not counted as reading them.",
}
preserve_copy(FOLDER / "batch-203-jmdict.xml", packet)
write_json(FOLDER / "batch-203-lexical-selection.json", dictionary)
support = []
for chosen in selection["selections"]:
    c, name, form = chosen["kanji"], chosen["article"], chosen["spelling"]
    eid, reading, sense = chosen["entryId"], chosen["reading"], chosen["senseNumber"]
    entry = families[eid]
    k = next(row for row in entry.findall("k_ele") if row.findtext("keb") == form)
    r = next(row for row in entry.findall("r_ele") if row.findtext("reb") == reading)
    s = entry.findall("sense")[sense - 1]
    assert teachable_lexical_pair(entry, form, reading, sense)
    assert not k.findall("ke_inf") and not r.findall("re_inf")
    assert not s.findall("stagk") and not s.findall("stagr")
    row = {
        "kanji": c, "article": name, "newArticle": name not in before["files"],
        "primaryReading": reading, "entryIds": [eid],
        "senseNumbers": [sense, *chosen.get("additionalSenseNumbers", [])],
        "senseNumber": sense,
        "priorityTags": [e.text for e in k.findall("ke_pri")],
        "readingPriorityTags": [e.text for e in r.findall("re_pri")],
        "spellingFlags": [], "readingFlags": [],
        "senseFlags": [e.text for e in s.findall("misc")],
        "reason": chosen["reason"],
    }
    if not row["priorityTags"]:
        row["untaggedJustification"] = chosen["reason"]
    if form != metadata(ROOT, name)["word"]:
        row["spelling"] = form
    support.append(row)
supplementary = []
for c, target in (("察", "亮"), ("五", "伍"), ("人", "伶"), ("藍", "伽")):
    row = copy.deepcopy(next(item for item in support if item["kanji"] == target))
    row["kanji"] = c
    row.pop("untaggedJustification", None)
    if c == "五":
        row.pop("spelling")
        entry = families["1268060"]
        row["priorityTags"] = [v.text for v in entry.find("k_ele").findall("ke_pri")]
    row["reason"] = "Reciprocal navigation for the same verified support article; preserve the retained card's reading curation."
    supplementary.append(row)
all_mappings = support + supplementary
assert len(all_mappings) == 9
for row in all_mappings:
    name = row["article"]
    meta = metadata(ROOT, name)
    text = ROOT.joinpath(*name.split("/")).read_text("utf-8")
    support_spelling(row, meta, text, row["kanji"], [families[e] for e in row["entryIds"]])
    assert meta["reading"] == row["primaryReading"]
    assert "jlpt" not in meta or not row["newArticle"]

reused_paths = ["kanji/五.md", "kanji/人.md", "kanji/察.md", "kanji/藍.md", "words/五.md"]
reused = []
for name in reused_paths:
    old = git(name).decode("utf-8").replace("\r\n", "\n")
    new = ROOT.joinpath(*name.split("/")).read_text("utf-8")
    import yaml
    old_meta, new_meta = (yaml.safe_load(text.split("---", 2)[1]) for text in (old, new))
    if name == "words/五.md":
        assert not old_meta.get("quiz_exclusions")
        assert new_meta.get("quiz_exclusions", []) in ([], ["五つ"])
        new_meta.pop("quiz_exclusions", None)
    assert old_meta == new_meta, name
    a, b = old.splitlines(keepends=True), new.splitlines(keepends=True)
    changes = [op for op in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes() if op[0] != "equal"]
    assert changes
    start_a, start_b = max(0, changes[0][1] - 1), max(0, changes[0][3] - 1)
    end_a, end_b = changes[-1][2], changes[-1][4]
    old_part, new_part = "".join(a[start_a:end_a]), "".join(b[start_b:end_b])
    while old.count(old_part) != 1 and start_a > 0 and start_b > 0:
        start_a -= 1
        start_b -= 1
        old_part, new_part = "".join(a[start_a:end_a]), "".join(b[start_b:end_b])
    assert old.count(old_part) == 1 and old.replace(old_part, new_part, 1) == new, name
    reused.append({
        "article": name, "before": old_part, "after": new_part,
        "reason": "Bounded reciprocal link/source note or the exact same-family 伍 numeral explanation; retain identity, reading, level and unrelated teaching. A direct 五/五つ guard, if present, is separately recorded.",
        "baseGitSha256": sha(git(name)), "draftNormalizedSha256": sha(new.encode()),
    })

source_only_ids = {
    ("亮", "あきらか"): ["1532310"],
    ("伊", "かれ"): [],
    ("伍", "いつつ"): ["1268070"],
    ("伶", "リョウ"): [], ("伶", "わざおぎ"): [],
    ("伽", "カ"): ["2223080"], ("伽", "キャ"): ["1189460"],
    ("伽", "ギャ"): ["1854000"], ("伽", "とぎ"): ["1189430"],
}
dispositions, projections, quiz = [], [], {}
for chosen in selection["selections"]:
    c = chosen["kanji"]
    meta, frozen = metadata(ROOT, f"kanji/{c}.md"), by_kanji[c]["metadata"]
    for key in ("kanji", "strokes", "radical", "radicalNumber", "onyomi", "kunyomi"):
        assert meta[key] == frozen[key], (c, key)
    for kind, field, selected_field in (
        ("on", "onyomi", "quizOnyomi"), ("kun", "kunyomi", "quizKunyomi")
    ):
        assert meta[selected_field] == chosen[selected_field]
        for raw in meta[field]:
            selected = raw in meta[selected_field]
            row = {
                "kanji": c, "kind": kind, "reading": raw, "selected": selected,
                "entryIds": [chosen["entryId"]] if selected else source_only_ids[c, raw],
                "reason": chosen["reason"] if selected else chosen["sourceOnly"][raw],
            }
            if selected:
                row["article"] = chosen["article"]
            else:
                row["sourceOnly"] = True
            dispositions.append(row)
    projections.append({
        "kanji": c, "quizOnyomi": meta["quizOnyomi"], "quizKunyomi": meta["quizKunyomi"],
        "onKeys": offered_keys(meta["quizOnyomi"]), "kunKeys": offered_keys(meta["quizKunyomi"]),
    })
    quiz[c] = {
        "title": meta["title"], "distractors": meta["distractors"],
        "labels": [metadata(ROOT, f"kanji/{other}.md")["title"] for other in meta["distractors"]],
    }
assert len(dispositions) == 14 and sum(r["selected"] for r in dispositions) == 5
characters = json.loads((RESEARCH / "kanjipedia-readings.json").read_bytes())
for c, row in characters.items():
    cache = RESEARCH / "kanjipedia-cache" / (
        "https_www_kanjipedia_jp_kanji_" + row["url"].rsplit("/", 1)[1] + ".html")
    row["responseSha256"] = sha(cache.read_bytes())
    row["readings"] = row["on"] + row["kun"]
    row["inspection"] = "Actual headed reading, meaning and formation sections inspected; 亮's meaningful cached section was inspected separately from its footer."
    row["strokes"] = by_kanji[c]["metadata"]["strokes"]
for name in ("stroke-evidence.json", "support-policy-original.json"):
    preserve_copy(FOLDER / ("batch-203-" + name), (RESEARCH / name).read_bytes())
membership = {
    "schemaVersion": 1, "batch": "203", "selectionBase": BASE, "baseCommit": BASE,
    "membership": MEMBERS,
    "members": [{"kanji": c, "sourceRow": by_kanji[c]["sourceRow"]} for c in MEMBERS],
}
preserve_copy(FOLDER / "batch-203-membership.json",
              (json.dumps(membership, ensure_ascii=False, indent=2) + "\n").encode())
word_rows = []
for name in sorted({row["article"] for row in support}):
    meta = metadata(ROOT, name)
    if meta.get("quiz_exclusions"):
        word_rows.append({"word": meta["word"], "exclude": meta["quiz_exclusions"]})
ledger = {
    "schemaVersion": 1, "batch": "203", "governingIssue": 60,
    "base": BASE, "baseCommit": BASE, "selectionBase": BASE,
    "members": MEMBERS, "membership": MEMBERS, "drafted": MEMBERS,
    "runtimePublished": False, "status": "local-draft-awaiting-independent-review",
    "selectionReason": "Next five still-absent frozen name-use rows after accepted B202; four new support articles and one verified same-family numeral reuse. No name-reading or constituent scope expansion.",
    "acceptedBaselineAccounting": {
        "sourceRows": 1232, "frozenAdditions": 1228, "preexistingSourceMembers": 4,
        "delivered": 1038, "n1": 1032, "preservedN2": 6,
        "remaining": 190, "remainingJoyo": 0, "remainingNameUse": 190,
    },
    "draftOnlyAccounting": {
        "newKanji": 5, "newWords": 4, "newStrokeFiles": 5,
        "runtimeFiles": len(current["files"]), "notYetDelivered": MEMBERS,
    },
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[r["kanji"], r["article"]] for r in all_mappings],
    "changedReusedPassages": reused,
    "dictionaryPackets": [{"selection": "batch-203-lexical-selection.json", "xml": "batch-203-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz,
    "wordQuizAudit": {
        "directExclusions": word_rows,
        "scope": "Direct context-free label overlaps; exclusions are not transitive synonym classes. Literal expected cases and native replay remain separately bound.",
    },
    "kanjiQuizAudit": {
        "directExclusions": [{"kanji": c, "exclude": metadata(ROOT, f"kanji/{c}.md")["quiz_exclusions"]} for c in MEMBERS],
        "scope": "Individual character meanings and ordinary secondary senses, not universal compound substitutions. Curated/fallback checks remain separate.",
    },
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json",
        "dictionaryChecks": dictionary["inspection"], "characterEntries": characters,
        "readingSafetyAdditions": {"亮": [], "伊": [], "伍": [], "伶": [], "伽": ["ギャ"]},
        "reusedReadingSafetyAdditions": {}, "supplementalWordReadings": {},
        "authorSelection": selection,
        "additionalContext": json.loads((RESEARCH / "additional-context-sources.json").read_bytes()),
        "formationNotes": {c: "Attributed Kanjipedia phonetic analysis; mnemonic distinctions are not additional etymology claims." for c in MEMBERS},
        "senseBoundaries": [
            "亮察 variant recognition is from JMdict/Nikkoku; the inspected Daijisen heading is 了察／諒察, supporting the same lexical family's meaning and grammar.",
            "伽藍 primary sense1 and the separately flagged suffix sense2 are retained distinctly; Daijisen independently supports the temple-buildings use.",
            "伍/五 is a same-reading, same-sense alternate in1268060, not a new identity or a promotion of outdated伍つ.",
            "伶人 shrine use is independently supported by Kokugakuin; the narrow historical Daijisen official post does not exhaust the musical role.",
        ],
        "confusableInventory": "The current confusable-words candidate inventory was checked for the new titles and five/word comparisons; no exact listed pair was found. Pair decisions use actual labels and complete families, not that absence as proof.",
    },
    "sourceRows": [by_kanji[c] for c in MEMBERS],
    "strokeEvidence": "batch-203-stroke-evidence.json",
    "policy": {
        "support": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7058679348",
        "priorityExtension": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7112026459",
        "review": "Three blind verified-family facets with serial review processes and tools; no independent approval is implied by author checks.",
    },
    "reviewClosed": [], "published": [],
    "limits": [
        "Unpublished author draft, not independent review, rendered-reader acceptance, CI/ZIP/package delivery or native Android/phone/font certification.",
        "The first draft's 伊 typing hint had71 code points; the existing validator rejected it. It was shortened without changing the validator and the content validation rerun passed.",
        "An exact contemporary official-letter attestation for ご亮察 was not established; examples are explicitly framed spelling-recognition sentences.",
    ],
}
write_json(destination, ledger)
print(json.dumps({
    "batch": "203", "dictionaryFamilies": len(families), "reciprocalPairs": len(all_mappings),
    "reusedArticles": len(reused), "readingRows": len(dispositions),
    "selectedRawReadings": sum(r["selected"] for r in dispositions), "published": False,
}, ensure_ascii=False))
