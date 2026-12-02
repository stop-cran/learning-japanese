"""Synchronize B187 source records after the bounded initial-review corrections."""
import hashlib
import json
import subprocess
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
initial = json.loads((files / "b187-panel-state.json").read_bytes())["snapshot"]
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == initial
changed = subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
     "diff", "--name-only", "--", "kanji", "words"]).decode().splitlines()
assert len(changed) == 13, changed
ledger_path = root / "docs/n1-sources/batch-187-progress.json"
selection_path = root / "docs/n1-sources/batch-187-jmdict-selection.json"
external_path = root / "docs/n1-sources/batch-187-external-evidence.json"
ledger = json.loads(ledger_path.read_bytes())
selection = json.loads(selection_path.read_bytes())
external = json.loads(external_path.read_bytes())
expansion = files / "b187-review-evidence/dictionary-expansion"
new_selection = json.loads((expansion / "selection.json").read_bytes())
assert "reviewCorrections" not in ledger["sources"]
assert len(selection["entryIds"]) == 242 and len(new_selection["entryIds"]) == 244
selection["entryIds"] = new_selection["entryIds"]
selection["requestedForms"].update(new_selection["newForms"])
selection["inspection"].update(completeFamiliesRead=244, reviewExpansionPartsFullyRead=1)
selection["limits"] = (
    "All244 complete pinned families inspected:242 before initial review and two complete "
    "review-added comparison families. Original evidence remains preserved. Dictionary "
    "recognition is not a frequency measurement or native-speaker approval."
)


def line(path, prefix):
    matches = [item for item in (root / path).read_text("utf-8").splitlines()
               if item.startswith(prefix)]
    assert len(matches) == 1, (path, prefix)
    return matches[0]


for row in ledger["changedReusedPassages"]:
    path, after = row["article"], row["after"]
    if path == "words/聞く.md" and after.startswith("聴く (きく)"):
        row["after"] = line(path, "聴く (きく)")
    elif path == "words/聞く.md" and after.startswith("聞く is the all-purpose"):
        row["after"] = (root / path).read_text("utf-8").split(
            "## Distinctive meaning\n\n", 1)[1].strip()
    elif path == "kanji/聞.md" and after.startswith("- 聞く covers"):
        row["after"] = line(path, "- Compare 音楽")
    elif path == "kanji/四.md" and after.startswith("- 四角"):
        row["after"] = line(path, "- 四角") + "\n" + line(path, "- [四肢]")
    elif path == "kanji/太.md" and after.startswith("- [太る]"):
        row["after"] = line(path, "- [太る]")
    assert row["after"] in (root / path).read_text("utf-8"), path
for row in ledger["readingDispositions"]:
    if row["kanji"] == "肝" and row["reading"] == "カン":
        assert row["article"] == "words/肝臓.md"
        row["reason"] = (
            "肝臓/かんぞう directly supplies 肝's カン. 肝心/かんじん also supplies カン; "
            "its voiced ジン belongs to 心, not to 肝."
        )
added = {"肝": ["臍"], "肝心": ["主要"]}
for row in ledger["wordQuizAudit"]["directExclusions"]:
    for word in added.get(row["word"], []):
        assert word not in row["exclude"]
        row["exclude"].append(word)
ledger["wordQuizAudit"]["evidence"] = (
    "Complete pinned families, actual comparison articles and initial sampled labels support "
    "the added direct肝/臍 and肝心/主要 pairs. Exact initial/current full- and partial-pool "
    "regressions and original-reviewer confirmations remain pending."
)
ledger["sources"]["dictionaryChecks"] = (
    "All244 complete families inspected:242 in ten initial and one expansion part, plus two "
    "complete review-added families in one bounded part. Nine pertinent original families "
    "were rechecked in full. Actual臍 and主要 articles were read, as were all mapped "
    "baseline and reused articles and the previously recorded comparison scope."
)
ledger["sources"]["readingSafetyEvidence"]["肥"] = (
    "こ.える,こ.やす,こ.やし share ReadingKey.stem=こ. quizReadings retains the first raw "
    "rowこ.える; quizKeys and the displayed answer areこえる. One queued key, not three. "
    "肥る1408220 is rare; that flag does not apply to太る or every selected肥 word."
)
ledger["sources"]["reviewCorrections"] = {
    "initialSnapshot": initial,
    "status": "Authored; corrected validation and original-reviewer confirmation pending.",
    "changedArticles": changed,
    "meaningPairs": [["肝", "臍"], ["肝心", "主要"]],
    "pairEvidence": {
        "肝/臍": "1214630 sense3 and1571170 sense3; actual initial sampled label navel; central point.",
        "肝心/主要": "1590870 sense1 includes main;1326320 sense1 includes main/principal. Initial sampled label main; principal.",
        "boundary": "Direct displayed-English ambiguity, not unrestricted Japanese substitution or a transitive exclusion group.",
    },
    "selectorHeaderChanges": {
        "words/肝.md": {"quiz_exclusions_added": ["臍"]},
        "words/肝心.md": {"quiz_exclusions_added": ["主要"]},
    },
    "rarity": (
        "Remove the rare qualifier from太る on太. It belongs to肥る, as already correctly "
        "stated on肥 and the reused word. Their primary identities and levels are unchanged."
    ),
    "lexicalIdentity": "試聴 is a different word with the same reading, not a spelling variant of視聴.",
    "queuedReading": (
        "Separate the grouping stemこ from the queued/raw rowこ.える and full answerこえる. "
        "No metadata, selected row, actual projected key or count changes."
    ),
    "learnerWording": (
        "Remove frozen-metadata/priority-tag prose from羅,肖 and肢; add薄物'sうすもの reading "
        "and distinguish the standalone textile noun羅/ら from the full compounds. Explain "
        "足's transport/ride sense. Restore concrete ask/listen examples on聞 and qualify "
        "聴く's official-questioning use consistently in聞く. Mark四肢 anatomical/formal on四."
    ),
    "taishin": (
        "Make the productive耐震+工事 noun combination explicit. The sentence remains "
        "author-written, not an exact dictionary headword or a quoted public-source example. "
        "A later separate public government search again returned only general seismic-safety "
        "pages, not the requested phrase; it supplies no attestation. No denied fetch was retried."
    ),
    "optionalClarifications": (
        "経典's broader scripture sense is explicit. 羅馬 now links its previously inspected "
        "lexical source. 肝'sカン disposition directly names肝臓 rather than only explaining心's voicing."
    ),
    "reviewProcess": (
        "All three initial request/dispatch/response families verified; every shared article "
        "returned completely. All initial processes and tool calls passed seriality. Original "
        "reports and failed calls remain preserved; no other review is given to initial reviewers."
    ),
    "limits": "Source-backed author reconciliation and proposed fixes, not independent closure or publication.",
}
external["reviewSourceEvidence"] = {
    "inspected": "2026-12-02",
    "newDictionaryFamilies": new_selection["newForms"],
    "completeAddedFamiliesRead": 2,
    "pairSenses": {
        "肝/臍": "1214630 sense3: crux/essential point;1571170 sense3: most important part/main point.",
        "肝心/主要": "1590870 sense1: essential/main;1326320 sense1: main/principal/major.",
    },
    "priorKanjipediaEvidence": (
        "The original external observations and characterEntries record the actual author-inspected "
        "entries for聴す,肪,羅,翁,肖 and肢. They are supplied evidence, not successful independent "
        "reviewer fetches. The correctness reviewer did not read those two initial packet files. "
        "No permission-denied request was retried or bypassed."
    ),
    "taishin": (
        "Complete耐震1410370 and工事1278130 families support the component meanings; the "
        "school sentence is an original productive noun-combination example. No exact pinned "
        "headword or public quotation is claimed. The later government search supplied no exact "
        "phrase evidence. The revised explanation states the combination rather than calling "
        "the example an attested dictionary construction."
    ),
    "kyoten": "1251620 includes sacred books/sutras/scriptures, explicitly including Bible and Koran; not Buddhist-only.",
    "limits": "Full pinned families and previously attributed author web evidence. No fresh independent web, native-speaker, device or arbitrary-pool certification.",
}
ledger["status"] = "Review corrections authored; confirmation pending"
for path, value in ((ledger_path, ledger), (selection_path, selection), (external_path, external)):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
payload = (expansion / "families.xml").read_bytes()
(root / "docs/n1-sources/batch-187-jmdict.xml").write_bytes(payload)
print(json.dumps({"initialSnapshot": initial, "changedArticles": len(changed),
                  "completeFamilies": 244, "addedDirectPairs": 2,
                  "xmlSha256": hashlib.sha256(payload).hexdigest(),
                  "runtimePublished": False}))
