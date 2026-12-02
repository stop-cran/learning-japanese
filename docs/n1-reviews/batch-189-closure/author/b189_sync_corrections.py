"""Synchronize bounded B189 prose fixes without changing lexical or quiz identities."""
import hashlib
import json
import subprocess
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
initial = json.loads((files / "b189-panel-state.json").read_bytes())["snapshot"]


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args])


assert git("rev-parse", "HEAD").decode().strip() == initial
changed = git("diff", "--name-only", "--", "kanji", "words").decode().splitlines()
assert len(changed) == 13, changed
for name in changed:
    before = git("show", initial + ":" + name).decode().replace("\r\n", "\n")
    after = (root / name).read_text("utf-8")
    assert before.split("---", 2)[1] == after.split("---", 2)[1], name
ledger_path = root / "docs/n1-sources/batch-189-progress.json"
selection_path = root / "docs/n1-sources/batch-189-jmdict-selection.json"
external_path = root / "docs/n1-sources/batch-189-external-evidence.json"
ledger = json.loads(ledger_path.read_bytes())
selection = json.loads(selection_path.read_bytes())
external = json.loads(external_path.read_bytes())
expansion = files / "b189-review-evidence/dictionary-expansion-final"
new_selection = json.loads((expansion / "selection.json").read_bytes())
assert "reviewCorrections" not in ledger["sources"]
assert len(selection["entryIds"]) == 209 and len(new_selection["entryIds"]) == 211
selection["entryIds"] = new_selection["entryIds"]
selection["requestedForms"].update(new_selection["newForms"])
selection["inspection"].update(completeFamiliesRead=211, reviewExpansionPartsFullyRead=1)
selection["limits"] = (
    "All211 complete pinned families inspected:209 before initial review and two review-added "
    "comparison families. Separate initial and210-family intermediate packets are preserved. "
    "Recognition is not frequency evidence or native-speaker approval."
)
ledger["sources"]["dictionaryChecks"] = (
    "All211 complete families inspected:209 before initial review and two added comparison "
    "families,1293780 and2004710. Complete1365010,1695530,1424550,1602800,2146300,2464550 "
    "and1283060 were rechecked against the precise reviewer claims; actual中心,最近 and香水 "
    "cards were read. Initial inspection scope remains as recorded in the external evidence."
)
ledger["sources"]["reviewCorrections"] = {
    "initialSnapshot": initial,
    "status": "Authored; corrected validation and original-reviewer confirmation pending.",
    "changedArticles": changed,
    "meaningPairs": [],
    "selectorHeaderChanges": {},
    "fragranceExample": (
        "Replace the author-writtenかんばしい scent example with a short attributed Kanjipedia "
        "flower/fragrance model from the actualかんばしい lexical entry0006341500. Its separate "
        "かぐわしい entry does not invalidate this use or establish comparative frequency. "
        "Do not add an unsupported rare/literary label or preferred-reading claim."
    ),
    "navigationAndIdentity": (
        "Explain thatなかご1695530 can be written茎,中子 or中心, distinct from linked中心/"
        "ちゅうしん1424550; preserve frozen metadata and practice selection. Link最近1293780 "
        "from細菌's homophone warning and香水1283060 from芳香's product contrast."
    ),
    "comprehensibility": (
        "Replace the ambiguous kindling-branch jargon in薪's word and kanji explanations with "
        "plain overlapping firewood uses, respecting1365010'sたきぎ-only second sense. Parse "
        "風薫る五月 as a seasonal noun phrase, identify薫 spelling, and explain what modifies "
        "五月. Simplify source-only prose on茎,藤 and藍 without removing source-only markers."
    ),
    "sourceDiscovery": (
        "Grok did not locate several primary entries, which are supplied inprimary-1, and "
        "2464550 was already in the initial packet. The complete confirmation family index "
        "must locate them explicitly. 藤 now names the usually-kana Chinese-moonseed sense "
        "ofつづらふじ2464550 separately from conflictかっとう1208780. This is not a new "
        "reading or an invented substitute, and confirmation remains necessary."
    ),
    "optionalPolish": (
        "State薪's standard-tableたきぎ/outside-tableまき classification without invalidating "
        "まき; qualify舟's small/hand-propelled tendency; replace English kunpuu with the "
        "Japanese term and gloss; keepボートレース2004710's broad boat-race gloss separate "
        "from競艇's motorboat-sport sense. Use2146300's night/by-fire scope for薪能 rather "
        "than adding outdoor. Make艦艇's reinforcing combination clearer."
    ),
    "unchangedBoundaries": (
        "All13 changed article front matters are byte-identical after line-ending normalization. "
        "No title, reading, primary array, level, membership, curated key, exclusion, distractor, "
        "required reciprocal mapping or reused article changes in this correction."
    ),
    "reviewProcess": (
        "All three actual requested/dispatch/response families and26 complete shared article "
        "returns verified. GPT and Grok initial reviews were serial. Claude's one concurrent "
        "two-read response is preserved as noncompliant and requires full serial correctness "
        "replay. GPT had13 denied incorrect out-of-packet paths and one denied web fetch; "
        "no denied path or URL is retried and permissions are not expanded. Grok's failed "
        "ranges and denied fetch remain in the original trace. Initial reports remain unchanged."
    ),
    "limits": (
        "Author reconciliation only, not independent closure. Initial GPT classified only a "
        "sample of3668 labels; no exhaustive semantic/native/device acceptance is claimed. "
        "Unverified dated舶来 register and optional extra風/来/態 explanations are not required "
        "changes. The existing explicitかんばしくない explanation remains."
    ),
}
external["method"] = external["method"].replace("Two short", "Three short")
external["dictionaryInspection"]["completeFamiliesRead"] = 211
external["dictionaryInspection"]["source"] = "review-evidence/dictionary-expansion-final/families.xml"
external["dictionaryInspection"]["expansions"].append({
    "source": "review-evidence/dictionary-expansion-final/new-families.txt",
    "completeFamiliesFullyRead": 2,
})
observations = json.loads((files / "b189-review-source-observations.json").read_bytes())
external["reviewSourceEvidence"] = {
    "inspected": "2026-12-02",
    "newDictionaryFamilies": new_selection["newForms"],
    "completeAddedFamiliesRead": 2,
    "freshObservations": observations["observations"],
    "senseChecks": {
        "薪": "1365010 sense1 is usuallyまき and includes cut/split logs; sense2 is restricted toたきぎ and includes kindling/firewood. Do not present an exclusive material partition.",
        "薪能": "2146300 describes noh performed at night by a fire. The revised wording stays within that evidence.",
        "葛藤": "1208780 hasかっとう conflict/discord;2464550 hasつづらふじ, with usually-kana Chinese moonseed in sense1 and complex inter-relationship in sense2. The plant qualification is sense-local.",
        "中心": "1695530 hasなかご and spellings中子/中心/茎;1424550 is the distinctちゅうしん family. Equal spelling does not establish support identity.",
        "舟": "1602800 sense1 qualifies舟 as often small and hand-propelled, not an absolute size rule.",
        "ボートレース": "2004710 glosses boat race only; it does not by itself prove an exclusively motorboat meaning.",
    },
    "reviewEvidenceLimits": (
        "Complete family211 packet and explicit locations will be supplied. The previous "
        "report's not-located entries are a reviewer discovery limitation, not missing pinned "
        "evidence or proof of linguistic error. Attributed Kanjipedia observations are author "
        "inspection, not successful independent reviewer fetches."
    ),
    "deniedUrlsNotRetried": [
        "https://kotobank.jp/word/芳しい-441456",
        "https://www.kanjipedia.jp/kanji/0001760400",
        "https://jisho.org/search/%E8%96%AA",
    ],
    "limits": "No comparative frequency, native-speaker, phone or Android approval.",
}
ledger["status"] = "Review corrections authored; confirmation pending"
for path, value in ((ledger_path, ledger), (selection_path, selection), (external_path, external)):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
payload = (expansion / "families.xml").read_bytes()
(root / "docs/n1-sources/batch-189-jmdict.xml").write_bytes(payload)
print(json.dumps({"initialSnapshot": initial, "changedArticles": len(changed),
                  "completeFamilies": 211, "selectorHeaderChanges": 0,
                  "xmlSha256": hashlib.sha256(payload).hexdigest(),
                  "runtimePublished": False}))
