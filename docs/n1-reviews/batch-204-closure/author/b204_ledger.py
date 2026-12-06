"""Bind the unpublished B204 tree, exact lexical evidence and retained edits."""
from pathlib import Path
import copy
import difflib
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET

import yaml

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
MEMBERS = list("佑倖倭偲匡叡")
FOLDER, RESEARCH = ROOT / "docs" / "n1-sources", F / "b204-research-v3"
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
destination = FOLDER / "batch-204-progress.json"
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
preparation_path = RESEARCH / "preparation-navigation-receipt.json"
preparation = json.loads(preparation_path.read_bytes())
assert selection["baseCommit"] == BASE and selection["members"] == MEMBERS
assert sha((RESEARCH / "author-selection.json").read_bytes()) == preparation["authorSelectionSha256"]
pending = [row for row in source if row["statusAtFreeze"] == "pending"]
present = [row for row in pending if row["article"] in before["files"]]
absent = [row for row in pending if row["article"] not in before["files"]]
assert (len(source), len(pending), len(present), len(absent)) == (1232, 1228, 1043, 185)
assert [row["kanji"] for row in absent[:10]] == selection["frontier"]
assert all(int(row["metadata"]["grade"]) == 9 for row in absent)
for name in ("source-index.json", "baseline-word-candidates.json"):
    assert (FOLDER / name).read_bytes().replace(b"\r\n", b"\n") == git(
        "docs/n1-sources/" + name).replace(b"\r\n", b"\n")
assert len(current["files"]) - len(before["files"]) == 18
for name, digest in preparation["draftFiles"].items():
    raw = ROOT.joinpath(*name.split("/")).read_bytes()
    assert sha(raw) == digest, name
    assert current["files"][name] == sha(raw.replace(b"\r\n", b"\n")), name

packet = (RESEARCH / "author-packet" / "families.xml").read_bytes()
dictionary = json.loads((RESEARCH / "author-packet" / "selection.json").read_bytes())
families = {e.findtext("ent_seq"): e for e in ET.fromstring(packet)}
assert list(families) == dictionary["entryIds"] and len(families) == 101
assert sha(packet) == dictionary["xmlSha256"]
def merge_context(folder, role):
    record = json.loads((RESEARCH / folder / "inventory.json").read_bytes())
    assert record["baseCommit"] == BASE
    assert record["dictionaryGzipSha256"] == dictionary["dictionaryGzipSha256"]
    for eid, binding in record["familyBindings"].items():
        raw = (RESEARCH / folder / (eid + ".xml")).read_bytes()
        assert sha(raw) == binding["sha256"] and len(raw) == binding["bytes"], eid
        entry = ET.fromstring(raw)
        assert entry.findtext("ent_seq") == eid and eid not in families, eid
        families[eid] = entry
        dictionary["familyBindings"][eid] = {
            **binding, "matchedTargets": [], "role": role,
            "writtenForms": [v.text for v in entry.findall("k_ele/keb")],
            "readings": [v.text for v in entry.findall("r_ele/reb")],
            "senseCount": len(entry.findall("sense")),
        }
    return record


context = merge_context("additional-context", "meaning-comparison-context")
guard_context = merge_context("guard-context", "literal-meaning-guard-context")
label_context = merge_context("label-context", "referenced-primary-word-context")
assert len(families) == 127
document = ET.Element("JMdict")
for eid in sorted(families, key=int):
    document.append(families[eid])
packet = ET.tostring(document, encoding="utf-8", xml_declaration=True) + b"\n"
dictionary["entryIds"] = sorted(families, key=int)
dictionary["xmlSha256"] = sha(packet)
dictionary["inspection"] = {
    "completeFamiliesRead": 127,
    "knownCompleteFamiliesRead": dictionary["entryIds"],
    "pendingEntryIds": [],
    "scope": "The expanded frontier's100 complete target-written families and distinct忍ぶ1467450 context were inspected before drafting. Nine additional complete comparison families and their existing articles were then inspected; fifteen remaining literal-guard families and unchanged baseline articles were read completely in three guard packets. Complete日本1582710 and明らか1532310 families and articles close the ordinary-word references. The31 snippet-screened body-only leads are not claimed as full article reads.",
}
packet_path = FOLDER / "batch-204-jmdict.xml"
if packet_path.exists() and packet_path.read_bytes() != packet:
    prior_document = ET.Element("JMdict")
    for eid in sorted(set(families) - set(label_context["familyBindings"]), key=int):
        prior_document.append(copy.deepcopy(families[eid]))
    prior_packet = ET.tostring(prior_document, encoding="utf-8", xml_declaration=True) + b"\n"
    assert packet_path.read_bytes() == prior_packet, "Unexpected source-packet edit"
    preserve_copy(F / "b204-source-125-before-label-context.xml", prior_packet)
    packet_path.write_bytes(packet)
else:
    preserve_copy(packet_path, packet)
write_json(FOLDER / "batch-204-lexical-selection.json", dictionary)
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
    for selected_sense in [sense, *chosen.get("additionalSenseNumbers", [])]:
        assert teachable_lexical_pair(entry, form, reading, selected_sense)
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
    assert form == metadata(ROOT, name)["word"]
    support.append(row)
supplementary = []
for c, target in (("天", "佑"), ("射", "倖"), ("心", "倖"), ("人", "倭"),
                  ("正", "匡"), ("知", "叡")):
    row = copy.deepcopy(next(item for item in support if item["kanji"] == target))
    row["kanji"] = c
    row.pop("untaggedJustification", None)
    row["reason"] = "Reciprocal navigation for the same verified support article; preserve the retained card's identity, level and reading curation."
    supplementary.append(row)
all_mappings = support + supplementary
assert len(all_mappings) == 12
for row in all_mappings:
    name = row["article"]
    meta = metadata(ROOT, name)
    text = ROOT.joinpath(*name.split("/")).read_text("utf-8")
    support_spelling(row, meta, text, row["kanji"], [families[e] for e in row["entryIds"]])
    assert meta["reading"] == row["primaryReading"] and "jlpt" not in meta
    assert name not in before["files"]

reused_paths = [f"kanji/{c}.md" for c in "天射心人正知"]
reused = []
for name in reused_paths:
    old = git(name).decode("utf-8").replace("\r\n", "\n")
    new = ROOT.joinpath(*name.split("/")).read_text("utf-8")
    assert old.split("---", 2)[1] == new.split("---", 2)[1], name
    assert yaml.safe_load(old.split("---", 2)[1]) == metadata(ROOT, name)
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
        "reason": "Add the exact support-word backlink and source identifier. Preserve all old metadata and teaching; 射's existing metadata paragraph is collapsed so its original IDs and the new ID are visible on the first Metadata line.",
        "baseGitSha256": sha(git(name)), "draftNormalizedSha256": sha(new.encode()),
    })

dispositions, projections, quiz, characters = [], [], {}, {}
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
                "entryIds": [chosen["entryId"]] if selected else chosen["sourceOnlyEntryIds"][raw],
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
    characters[c] = copy.deepcopy(chosen["characterSource"])
    characters[c]["readings"] = characters[c].get("on", []) + characters[c].get("kun", [])
    characters[c]["strokes"] = frozen["strokes"]
assert len(dispositions) == 19 and sum(r["selected"] for r in dispositions) == 6
preserve_copy(FOLDER / "batch-204-stroke-evidence.json", (RESEARCH / "stroke-evidence.json").read_bytes())
preserve_copy(FOLDER / "batch-204-support-policy-original.json",
              (FOLDER / "batch-203-support-policy-original.json").read_bytes())
membership = {
    "schemaVersion": 1, "batch": "204", "selectionBase": BASE, "baseCommit": BASE,
    "membership": MEMBERS,
    "members": [{"kanji": c, "sourceRow": by_kanji[c]["sourceRow"]} for c in MEMBERS],
}
preserve_copy(FOLDER / "batch-204-membership.json",
              (json.dumps(membership, ensure_ascii=False, indent=2) + "\n").encode())
word_rows = []
for name in sorted({row["article"] for row in support}):
    meta = metadata(ROOT, name)
    if meta.get("quiz_exclusions"):
        word_rows.append({"word": meta["word"], "exclude": meta["quiz_exclusions"]})
ledger = {
    "schemaVersion": 1, "batch": "204", "governingIssue": 60,
    "base": BASE, "baseCommit": BASE, "selectionBase": BASE,
    "members": MEMBERS, "membership": MEMBERS, "drafted": MEMBERS,
    "runtimePublished": False, "status": "local-draft-awaiting-independent-review",
    "selectionReason": selection["selectionReason"],
    "acceptedBaselineAccounting": {
        "sourceRows": 1232, "frozenAdditions": 1228, "preexistingSourceMembers": 4,
        "delivered": 1043, "n1": 1037, "preservedN2": 6,
        "remaining": 185, "remainingJoyo": 0, "remainingNameUse": 185,
    },
    "draftOnlyAccounting": {
        "newKanji": 6, "newWords": 6, "newStrokeFiles": 6,
        "runtimeFiles": len(current["files"]), "notYetDelivered": MEMBERS,
    },
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[r["kanji"], r["article"]] for r in all_mappings],
    "changedReusedPassages": reused,
    "dictionaryPackets": [{"selection": "batch-204-lexical-selection.json", "xml": "batch-204-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz,
    "wordQuizAudit": {
        "directExclusions": word_rows,
        "scope": "Direct context-free label overlaps, including ordinary intellect senses of 頭 and 脳. Exclusions are not transitive: the existing 頭脳/理解 pair does not by itself establish an 叡知/理解 pair. Literal expected cases and native replay remain separately bound.",
    },
    "kanjiQuizAudit": {
        "directExclusions": [{"kanji": c, "exclude": metadata(ROOT, f"kanji/{c}.md")["quiz_exclusions"]} for c in MEMBERS],
        "scope": "Individual character meanings and ordinary secondary senses, not universal compound substitutions. Curated/fallback checks remain separate.",
    },
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json",
        "dictionaryChecks": dictionary["inspection"], "characterEntries": characters,
        "readingSafetyAdditions": {
            "佑": ["たすけ"], "倖": ["へつらう"], "倭": [], "偲": [],
            "匡": [], "叡": ["かしこい"],
        },
        "reusedReadingSafetyAdditions": {}, "supplementalWordReadings": {},
        "authorSelection": selection,
        "additionalContext": context,
        "guardContext": guard_context,
        "labelContext": label_context,
        "literalWordCasesSha256": sha((F / "b204-word-cases.json").read_bytes()),
        "revisedIdentityScan": {
            "baseCommit": BASE, "selectedArticleFamilies": [r["entryIds"][0] for r in support],
            "primaryArticlesScanned": preparation["wordsScanned"],
            "primaryIdentityHits": preparation["selectedFamilySurfacePrimaryHits"],
            "preparationSha256": sha(preparation_path.read_bytes()),
            "scope": "Fresh exact selected-family primary scan includes1588680, replacing the rejected1483550. No existing identity was selected for reuse.",
        },
        "formationNotes": {c: characters[c]["formation"] for c in MEMBERS},
        "senseBoundaries": [
            "天佑 is divine help, not a spelling for every ordinary helping action.",
            "射倖心 cannot inherit 射幸心's written news2 tag; the named dictionary heading recognizes both.",
            "倭人 uses historical sense1; the Ainu-contrast sense2 is restricted to 和人.",
            "偲ぶ is distinct from 忍ぶ. Its inferential/passive use and archaic praise sense are not conflated with ordinary fond recollection.",
            "匡正 and 矯正 are separate lexical families; no search-only 匡体 is promoted.",
            "叡知 is an untagged unflagged written form in1588680. 英知 owns the written news1 tag. The separate Daijisen book heading and philosophical sense are not the ordinary wisdom teaching.",
            "只 and its 只今 draft are not integrated. The native17/768 reverse-reading failure is preserved in the set-aside record, not hidden by changing retained cards or the pinned dictionary.",
        ],
    },
    "sourceRows": [by_kanji[c] for c in MEMBERS],
    "strokeEvidence": "batch-204-stroke-evidence.json",
    "policy": {
        "support": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7058679348",
        "priorityExtension": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7112026459",
        "review": "Three blind verified-family facets with serial review processes and tools; no independent approval is implied by author checks.",
    },
    "reviewClosed": [], "published": [],
    "limits": [
        "Unpublished author draft, not independent review, rendered-reader acceptance, CI/ZIP/package delivery or native Android/phone/font certification.",
        "Four untagged support choices need row-specific independent acceptance. The 叡知 choice retains the rejected tagged 比叡山 candidate and its actual114/128 bounded native failures; no priority-policy waiver is claimed.",
        "勺's128/192 bounded native failures are a separate unpublished fixture. Frozen fields and the app have not been changed to hide either blocker.",
        "The draft backlink on 今 was removed exactly when 只 was set aside. 今 is byte-identical to the accepted base.",
        "A named source's recognition and contemporary spelling attestation are not frequency measurements. Original model examples are not presented as quotations.",
        "Historical406 drafts remain outside this batch's acceptance; no source-row or publication credit is granted by this ledger.",
    ],
}
write_json(destination, ledger)
print(json.dumps({
    "batch": "204", "dictionaryFamilies": len(families), "reciprocalPairs": len(all_mappings),
    "reusedArticles": len(reused), "readingRows": len(dispositions),
    "selectedRawReadings": sum(r["selected"] for r in dispositions), "published": False,
}, ensure_ascii=False))
