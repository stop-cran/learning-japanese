"""Record exact B209 membership, lexical support, retained changes and author limits."""
from pathlib import Path
import copy
import difflib
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "48921d4f1b586fd53e14c2e9c91a31f3487a2a3f"
MEMBERS = list("恕悌惇惟惣慧")
PREP, DEST = F / "b209-prepared-v1", ROOT / "docs" / "n1-sources"
RETAINED = [f"kanji/{c}.md" for c in "忠厚思菜眼総"] + ["words/おかず.md"]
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
assert not (DEST / "batch-209-progress.json").exists()
initial = json.loads((F / "b209-draft-v1" / "selection.json").read_bytes())
revision = json.loads((F / "b209-author-revision-v2.json").read_bytes())
decisions = json.loads((F / "b209-research-decisions.json").read_bytes())
source_raw = git("docs/n1-sources/source-index.json")
source = {row["kanji"]: row for row in json.loads(source_raw)}
before = json.loads(git("manifest.json"))
current_raw = (ROOT / "manifest.json").read_bytes()
current = json.loads(current_raw)
assert revision["manifestSha256"] == sha(current_raw)
pending = [row for row in source.values() if row["statusAtFreeze"] == "pending"]
present = [row for row in pending if row["article"] in before["files"]]
assert len(source) == 1232 and len(pending) == 1228 and len(present) == 1071
levels = [metadata(ROOT, row["article"])["jlpt"] for row in present]
assert levels.count(1) == 1065 and levels.count(2) == 6
assert len(current["files"]) - len(before["files"]) == 18
for name in ("source-index.json", "baseline-word-candidates.json"):
    assert (DEST / name).read_text("utf-8") == git("docs/n1-sources/" + name).decode().replace("\r\n", "\n")
dictionary = json.loads((PREP / "lexical-selection.json").read_bytes())
packet = (PREP / "families.xml").read_bytes()
assert sha(packet) == dictionary["xmlSha256"]
families = {entry.findtext("ent_seq"): entry for entry in ET.fromstring(packet)}
assert list(families) == dictionary["entryIds"] and len(families) == 92
support, supplementary = [], []
for chosen in initial["selections"]:
    c, name = chosen["kanji"], chosen["article"]
    meta, entry = metadata(ROOT, name), families[chosen["entryId"]]
    spelling = chosen["spelling"]
    senses = [chosen["senseNumber"], *chosen["additionalSenseNumbers"]]
    assert spelling == meta["word"]
    assert all(teachable_lexical_pair(entry, spelling, meta["reading"], number) for number in senses)
    written = next(row for row in entry.findall("k_ele") if row.findtext("keb") == spelling)
    reading = next(row for row in entry.findall("r_ele") if row.findtext("reb") == meta["reading"])
    assert not written.findall("ke_inf") and not reading.findall("re_inf")
    row = {
        "kanji": c, "article": name, "newArticle": True,
        "primaryReading": meta["reading"], "entryIds": [chosen["entryId"]],
        "senseNumbers": senses, "senseNumber": senses[0],
        "priorityTags": [node.text for node in written.findall("ke_pri")],
        "readingPriorityTags": [node.text for node in reading.findall("re_pri")],
        "spellingFlags": [], "readingFlags": [],
        "senseFlags": [node.text for node in entry.findall("sense")[senses[0]-1].findall("misc")],
        "reason": chosen["rationale"],
    }
    if not row["priorityTags"]:
        row["untaggedJustification"] = chosen["rationale"]
    support.append(row)
    for other in meta["kanji"]:
        if other == c:
            continue
        assert f"kanji/{other}.md" in before["files"]
        extra = copy.deepcopy(row)
        extra["kanji"] = other
        extra.pop("untaggedJustification", None)
        extra["reason"] = (
            "Add the exact reciprocal primary-spelling support link on a retained "
            "constituent; preserve identity, level, metadata, readings and curation."
        )
        supplementary.append(extra)
assert len(support) == 6 and len(supplementary) == 5
alternate = copy.deepcopy(next(row for row in support if row["kanji"] == "惣"))
alternate.update({
    "kanji": "総", "spelling": "総菜", "priorityTags": ["news2", "nf25"],
    "reason": (
        "Map 総 through the explicitly recorded alternate spelling 総菜 in the one "
        "惣菜 article. The shared reading/sense is verified; news2/nf25 belongs to "
        "総菜, not 惣菜. Keep one lexical article and add both reciprocal links."
    ),
})
entry = families["1399580"]
alternate_written = next(row for row in entry.findall("k_ele") if row.findtext("keb") == "総菜")
assert [node.text for node in alternate_written.findall("ke_pri")] == alternate["priorityTags"]
supplementary.append(alternate)
pairs = support + supplementary
assert len({(row["kanji"], row["article"]) for row in pairs}) == len(pairs) == 12
for row in pairs:
    name = row["article"]
    meta = metadata(ROOT, name)
    support_spelling(row, meta, (ROOT / name).read_text("utf-8"), row["kanji"],
                     [families[eid] for eid in row["entryIds"]])
    assert name not in before["files"] and "jlpt" not in meta
reasons = {
    "kanji/忠.md": "Add 忠恕 to チュウ and Common words, with its dictionary identity.",
    "kanji/厚.md": "Add 惇厚 to コウ and Common words, preserving the rare-spelling boundary.",
    "kanji/思.md": "Add 思惟 to シ and Common words, retaining both real readings in the word article.",
    "kanji/菜.md": "Add ordinary 惣菜 to サイ and Common words.",
    "kanji/眼.md": "Add 慧眼 to ガン and Common words without conflating insight and physical eyesight.",
    "kanji/総.md": "Add alternate 総菜 to ソウ and Common words, linking the single primary 惣菜 article.",
    "words/おかず.md": "Add reciprocal meal-clue acceptance for 惣菜 and an honest spelling cue; preserve identity, readings, title, level and exclusions.",
}
reused, retained_state = [], {}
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
    row = {"article": name, "before": old_part, "after": new_part,
           "reason": reasons[name], "baseGitSha256": sha(git(name)),
           "draftNormalizedSha256": sha(new.encode())}
    old_meta, old_hints = metadata_and_hint(old)
    new_meta, new_hints = metadata_and_hint(new)
    if name == "words/おかず.md":
        assert not old_hints and new_hints == [("typing_hint", "Start with お or 惣", False)]
        assert "typing_alternatives" not in old_meta and new_meta["typing_alternatives"] == ["惣菜"]
        row["typingAlternativesChange"] = {
            "before": None, "after": ["惣菜"],
            "reason": "Distinct families 1588930 and 1399580 share the ordinary meal clue; the real Type probe confirms explicit alternative credit.",
        }
        row["typingHintChange"] = {
            "before": None, "after": new_hints[0][1],
            "reason": "Keep both declared lexical answers while distinguishing the unrecognized 総菜 spelling; the article discloses the grader boundary.",
        }
    else:
        assert (old_meta, old_hints) == (new_meta, new_hints), name
    reused_changes(old, new, [row])
    reused.append(row)
    changes = {key: {"before": old_meta.get(key), "after": new_meta.get(key)}
               for key in set(old_meta) | set(new_meta)
               if old_meta.get(key) != new_meta.get(key)}
    retained_state[name] = {
        "baseNormalizedSha256": sha(old.encode()), "draftNormalizedSha256": sha(new.encode()),
        "metadataUnchanged": not changes and old_hints == new_hints,
        "metadataChanges": changes, "hintBefore": old_hints, "hintAfter": new_hints,
    }
source_only_ids = {
    ("恕", "ショ"): [], ("恕", "ゆる.す"): [], ("悌", "ダイ"): [],
    ("惇", "シュン"): [], ("惇", "ジュン"): [], ("惇", "あつ.い"): [],
    ("惟", "ユイ"): ["1309520"], ("惟", "おも.んみる"): ["2518010"],
    ("惟", "これ"): ["1628530"], ("惟", "おも.うに"): ["2394680"],
    ("惣", "すべ.て"): ["1595730"], ("慧", "エ"): ["2207770", "2743950"],
    ("慧", "さとい"): [],
}
dispositions, projections, quiz, characters = [], [], {}, {}
observations = json.loads((PREP / "publisher-observations.json").read_bytes())
for c in MEMBERS:
    meta = metadata(ROOT, f"kanji/{c}.md")
    assert all(meta[key] == source[c]["metadata"][key]
               for key in ("kanji", "strokes", "radical", "radicalNumber", "onyomi", "kunyomi"))
    table = (ROOT / "kanji" / f"{c}.md").read_text("utf-8").split("## Readings\n", 1)[1].split("## Common words", 1)[0]
    for kind, field, selected_field in (
        ("on", "onyomi", "quizOnyomi"), ("kun", "kunyomi", "quizKunyomi")
    ):
        for raw in meta[field]:
            selected = raw in meta[selected_field]
            row = {"kanji": c, "kind": kind, "reading": raw, "selected": selected}
            if selected:
                chosen, = [r for r in initial["selections"] if
                           (r["kanji"], r["kind"], r["sourceReading"]) == (c, kind, raw)]
                row.update(article=chosen["article"], entryIds=[chosen["entryId"]],
                           reason=chosen["rationale"])
            else:
                line, = [s for s in table.splitlines() if s.startswith(f"| {raw} |")]
                row.update(sourceOnly=True, entryIds=source_only_ids[(c, raw)],
                           reason=line.split("|", 3)[3].strip().removesuffix("|").strip())
            assert set(row["entryIds"]) <= families.keys()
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
                     "readingInventorySource": "Frozen KANJIDIC2 arrays; publisher differences and supplemental recognition remain qualified."}
assert len(dispositions) == 19 and sum(row["selected"] for row in dispositions) == 6
words = sorted({row["article"][6:-3] for row in support})
word_guards = [{"word": word, "exclude": metadata(ROOT, f"words/{word}.md")["quiz_exclusions"]}
               for word in words]
kanji_guards = [{"kanji": c, "exclude": metadata(ROOT, f"kanji/{c}.md")["quiz_exclusions"]}
                for c in MEMBERS]
assert len({tuple(sorted((row["word"], v))) for row in word_guards for v in row["exclude"]}) == 41
assert len({tuple(sorted((row["kanji"], v))) for row in kanji_guards for v in row["exclude"]}) == 55
paths = {f"kanji/{c}.md" for c in MEMBERS} | {f"strokes/{c}.json" for c in MEMBERS}
paths |= {row["article"] for row in support} | set(RETAINED)
assert len(paths) == 25
for name in paths:
    assert sha((ROOT / name).read_bytes().replace(b"\r\n", b"\n")) == current["files"][name], name
membership = {"schemaVersion": 1, "batch": "209", "selectionBase": BASE,
              "baseCommit": BASE, "membership": MEMBERS,
              "members": [{"kanji": c, "sourceRow": source[c]["sourceRow"]} for c in MEMBERS]}
ledger = {
    "schemaVersion": 1, "batch": "209", "governingIssue": 60,
    "base": BASE, "baseCommit": BASE, "selectionBase": BASE,
    "members": MEMBERS, "membership": MEMBERS, "drafted": MEMBERS,
    "runtimePublished": False, "status": "local-draft-awaiting-independent-review",
    "selectionReason": "Six source-backed name-use rows in the next bounded window. 怜 remains pin/scope-constrained by absent 悧. The rejected 孝悌 support does not authorize adding out-of-roster 孝.",
    "acceptedBaselineAccounting": {"sourceRows": 1232, "frozenAdditions": 1228,
        "preexistingSourceMembers": 4, "delivered": 1071, "n1": 1065, "preservedN2": 6,
        "remaining": 157, "remainingJoyo": 0, "remainingNameUse": 157},
    "draftOnlyAccounting": {"newKanji": 6, "newWords": 6, "reusedWords": 0,
        "changedRetainedWordArticles": 1,
        "newStrokeFiles": 6, "manifestFiles": len(current["files"]),
        "runtimeAggregateFiles": sum(len(v) for v in current.values() if isinstance(v, dict)),
        "notYetDelivered": MEMBERS},
    "supportMappings": support, "supplementaryMappings": supplementary,
    "requiredReciprocalPairs": [[row["kanji"], row["article"]] for row in pairs],
    "reciprocalPairScope": "Twelve: eleven primary-spelling constituent pairs plus 総/総菜 in the single 惣菜 article. No second word identity for 総菜.",
    "changedReusedPassages": reused,
    "dictionaryPackets": [{"selection": "batch-209-lexical-selection.json", "xml": "batch-209-jmdict.xml"}],
    "readingDispositions": dispositions, "curatedProjection": projections, "quizAudit": quiz,
    "wordQuizAudit": {"directExclusions": word_guards,
        "scope": "Forty-one distinct literal direct pairs, not transitive cliques or unrestricted synonymy. The previously exposed 忠恕/惇厚 pair is directly guarded."},
    "kanjiQuizAudit": {"directExclusions": kanji_guards,
        "scope": "Fifty-five distinct direct pairs; native checks are bounded by their recorded pools."},
    "sources": {
        "dictionaryPin": "continuation-20261201-inputs.json", "dictionaryChecks": dictionary,
        "characterEntries": characters,
        "readingSafetyAdditions": {"恕": ["おもいやる"], "悌": ["すなお", "やすらか"],
                                  "惇": ["まこと"], "惟": ["おもう", "ただ"],
                                  "惣": [], "慧": ["かしこい"]},
        "readingSafetyQualifications": "Supplemental recognition protects the diagnostic choices, not new frozen metadata or model keys. 悌's two supplemental keys are conservatively protected Jitsu 字訓, not promoted independent lexical examples.",
        "reusedReadingSafetyAdditions": {},
        "supplementalWordReadings": {"思惟": ["しゆい"], "慧眼": ["えげん"]},
        "publisherObservations": observations,
        "research": json.loads((F / "b209-research" / "baseline.json").read_bytes()),
        "comparisonContext": json.loads((F / "b209-context" / "receipt.json").read_bytes()),
        "supplementalContext": json.loads((F / "b209-context-supplement-v2" / "receipt.json").read_bytes()),
        "authorRevision": revision, "initialResearchDecisions": decisions,
        "heldWindowRows": initial["held"], "sourceIndexGitSha256": sha(source_raw),
        "baselineCandidatesGitSha256": sha(git("docs/n1-sources/baseline-word-candidates.json")),
    },
    "sourceRows": [source[c] for c in MEMBERS], "strokeEvidence": "batch-209-stroke-evidence.json",
    "policy": {
        "support": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7058679348",
        "priorityExtension": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7112026459",
        "review": "Three blind verified-family facets, with serial reviewer turns and tools. Author evidence is not independent acceptance.",
    },
    "reviewClosed": [], "published": [],
    "limits": [
        "No independent review or publication yet. Draft files are not delivered progress.",
        "Definition-based examples for 悌 and 惇厚 are labeled; no modern rare-spelling collocation frequency was established.",
        "The first supplemental capture's unrelated JMdict 2853891 is excluded; its mistaken URL-ID extraction is preserved in the author evidence.",
        "Native Kanji and Type use the real pinned core; Word MC uses exact extracted selectors and the recorded enum stand-in.",
        "Finite selected inputs/pools and source-backed direct pairs; no arbitrary-pool, exhaustive semantic-uniqueness, UI, importer/database/scheduler or phone claim.",
        "Type grading limits remain explicit for 敦厚, 総菜, 炯眼, しゆい and えげん; valid Japanese is not relabeled invalid.",
        "Retained 総 contains inherited U+2EAF. No font repair is included; Android issue 147 follows N1 content completion.",
        "Desktop/mobile render and final author rubric evidence are still pending at ledger creation.",
    ],
}
preserve(DEST / "batch-209-jmdict.xml", packet)
save(DEST / "batch-209-lexical-selection.json", {"schemaVersion": 1, "batch": "209", **dictionary})
save(DEST / "batch-209-stroke-evidence.json", {"baseCommit": BASE, "strokes": initial["strokes"]})
preserve(DEST / "batch-209-support-policy-original.json",
         (DEST / "batch-208-support-policy-original.json").read_bytes())
save(DEST / "batch-209-membership.json", membership)
save(DEST / "batch-209-progress.json", ledger)
draft = F / "b209-draft-v2"
draft.mkdir(exist_ok=False)
inventory = {}
for name in sorted(paths):
    raw = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
    target = draft.joinpath(*name.split("/"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
    inventory[name] = {"sha256": sha(raw), "bytes": len(raw)}
save(draft / "inventory.json", inventory)
save(draft / "selection.json", {
    **initial, "status": ledger["status"], "authorRevision": revision,
    "retained": retained_state,
    "initialDraftSelectionSha256": sha((F / "b209-draft-v1" / "selection.json").read_bytes()),
    "typingHints": {name: metadata_and_hint((ROOT / name).read_text("utf-8"))[1]
                    for name in sorted(paths) if name.startswith("words/")},
    "currentManifestSha256": sha(current_raw), "contentVersion": current["contentVersion"],
    "limits": ledger["limits"],
})
print(json.dumps({"batch": 209, "families": len(families), "reciprocalPairs": len(pairs),
                  "changedRetainedArticles": len(reused), "selectedRawRows": 6,
                  "sourceOnly": 13, "contentVersion": current["contentVersion"],
                  "published": False}, ensure_ascii=False))
