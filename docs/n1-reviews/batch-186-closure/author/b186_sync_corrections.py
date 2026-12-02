"""Synchronize generated B186 source records with the bounded review edits."""
import hashlib
import json
import subprocess
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b186-panel-state.json").read_bytes())
initial = state["snapshot"]
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == initial
changed = subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
     "diff", "--name-only", "--", "kanji", "words"]).decode().splitlines()
assert len(changed) == 14, changed
ledger_path = root / "docs/n1-sources/batch-186-progress.json"
selection_path = root / "docs/n1-sources/batch-186-jmdict-selection.json"
external_path = root / "docs/n1-sources/batch-186-external-evidence.json"
ledger = json.loads(ledger_path.read_bytes())
selection = json.loads(selection_path.read_bytes())
external = json.loads(external_path.read_bytes())
expansion = files / "b186-review-evidence/dictionary-expansion"
new_selection = json.loads((expansion / "selection.json").read_bytes())
assert "reviewCorrections" not in ledger["sources"]
assert len(selection["entryIds"]) == 214 and len(new_selection["entryIds"]) == 218
selection["entryIds"] = new_selection["entryIds"]
selection["requestedForms"].update(new_selection["newForms"])
selection["inspection"].update(completeFamiliesRead=218, reviewExpansionPartsFullyRead=1)
selection["limits"] = (
    "All218 complete pinned families inspected, including four complete review-added comparison "
    "families. The original214-family evidence remains in the initial review packet. Restrictions "
    "and sense-local flags are preserved; dictionary recognition is not frequency or native approval."
)
for row in ledger["supportMappings"] + ledger["supplementaryMappings"]:
    if row["article"] == "words/紛れる.md":
        row["senseNumbers"] = [1, 2, 4, 5]
    elif row["article"] == "words/紛らす.md":
        row["senseNumbers"] = [1, 2]
for row in ledger["changedReusedPassages"]:
    if row["article"] == "kanji/信.md":
        row["after"] = row["after"].replace(
            "Not every compound concerns belief: 通信 (つうしん)",
            "Not every compound concerns belief: [通信](../words/通信.md) (つうしん)")
        row["after"] = row["after"].replace("entries 1433410.", "entries 1433330, 1433410.")
        assert row["after"] in (root / row["article"]).read_text("utf-8")
added = {"紛れる": ["溶け込む", "浸る", "凝る"], "紛糾": ["対立"]}
for row in ledger["wordQuizAudit"]["directExclusions"]:
    for word in added.get(row["word"], []):
        assert word not in row["exclude"]
        row["exclude"].append(word)
ledger["wordQuizAudit"]["evidence"] = (
    "Complete pinned families, actual comparison articles and initial sampled labels support each "
    "direct pair. The review adds three mixing/absorption guards for紛れる and one confrontation "
    "guard for紛糾. Corrected bounded proofs and original-reviewer confirmations remain pending."
)
ledger["sources"]["dictionaryChecks"] = (
    "All218 complete families inspected:214 in the original seven initial and four expansion "
    "parts, plus four complete review-added families in one bounded part. Six relevant original "
    "families and the threeただす spelling families were rechecked. All mapped baseline and "
    "accepted reused articles, and the four new direct comparison articles, were fully read."
)
pairs = [["紛れる", "溶け込む"], ["紛れる", "浸る"],
         ["紛れる", "凝る"], ["紛糾", "対立"]]
ledger["sources"]["reviewCorrections"] = {
    "initialSnapshot": initial,
    "status": "Authored; corrected validation and original-reviewer confirmation pending.",
    "changedArticles": changed,
    "meaningPairs": pairs,
    "pairEvidence": {
        "紛れる/溶け込む": "1505010 sense1 and1546090 sense2; initial sampled label dissolve into; blend in.",
        "紛れる/浸る": "1505010 sense5 and1362570 sense2; initial sampled label be immersed; be absorbed in.",
        "紛れる/凝る": "1505010 sense5 and1239070 sense2; initial sampled label become stiff; get absorbed.",
        "紛糾/対立": "1505040 sense1 and1410290 sense1; initial sampled label opposition; confrontation.",
        "boundary": "Direct bare-prompt label ambiguity, not unrestricted Japanese substitution or transitive exclusion groups.",
    },
    "selectorHeaderChanges": {
        "words/紛れる.md": {"quiz_exclusions_added": added["紛れる"]},
        "words/紛糾.md": {"quiz_exclusions_added": added["紛糾"]},
    },
    "navigationAndSources": (
        "Correct two backward references and the糾 character-page label; link existing通信 in "
        "通信網 and信; cite1433330 in信,1957010 in紋,1957080 in累, and every explicitly taught "
        "sense in紛らす and紛れる. Preserve all42 reciprocal mappings and existing primary identities."
    ),
    "tadasu": (
        "Give the commonただす reading and move the qualified spelling explanation outside the "
        "table. 正す is ordinary in1376630 and marked irregular in the usually-kana1320660 and1610220 "
        "families. This is overlap, not an unrestricted substitution rule."
    ),
    "rui": (
        "Recognize the noun累/るい, trouble or harmful involvement, from existing1957080. No new "
        "word article, kun reading or scheduled key is introduced."
    ),
    "ruiseki": (
        "Replace the disputed score sentence with a simple noun construction using the actually "
        "attested compound累積赤字. Retain the transitive/intransitive explanation and distinguish "
        "the compound modifier from the sentence verb. This does not establish that the old "
        "grammatically valid score sentence was incorrect."
    ),
    "shinshi": (
        "The original article already cited the actual lexical source and the original author "
        "observation covered respectful adult-male use. Clarify that attribution in the footer; "
        "do not claim a fresh or successful reviewer fetch after its denied request."
    ),
    "translation": "The first紡ぐ translation now has an English subject rather than looking like an imperative.",
    "reviewProcess": (
        "Three actual distinct families and all29 common articles verified. Original Claude "
        "had one batched response with two simultaneous reads and remains noncompliant. A full "
        "serial replay is required, not just a diff confirmation. GPT and Grok initial traces "
        "passed seriality. Original failures and reports remain preserved."
    ),
    "lintCounts": {"baseErrors": 14, "baseWarnings": 76, "draftErrors": 14, "draftWarnings": 71},
    "limits": "Source-backed author reconciliation and proposed fixes, not independent closure or publication.",
}
external["reviewSourceEvidence"] = {
    "inspected": "2026-12-02",
    "newDictionaryFamilies": new_selection["newForms"],
    "completeAddedFamiliesRead": 4,
    "ruiseki": {
        "url": "https://kotobank.jp/word/%E7%B4%AF%E7%A9%8D-660361",
        "section": "Digital Daijisen, るい‐せき【累積】",
        "shortQuote": "累積赤字",
        "claim": "This compound is an actual dictionary usage example. The intended section also supports accumulation and accumulating.",
        "boundary": "Only the intended entry was used, not the long synonym list or other dictionaries on the page. The full new sentence is author-written, not a quoted corpus sentence.",
    },
    "shinshi": {
        "url": "https://www.kanjipedia.jp/kotoba/0003638000",
        "evidence": "Original observations already record both courteous-person and respectful-adult-male uses, from author inspection before the initial reviews. The initial learner footer already links this exact lexical entry.",
        "boundary": "The reviewer's fetch was denied because interactive approval was unavailable. No retry or permission bypass occurred. This is attributed prior author evidence, not fresh independent retrieval.",
    },
    "tadasu": {
        "entries": ["1320660", "1376630", "1610220"],
        "claim": "All three families haveただす. 正す is ordinary for correct/rectify and an irregular spelling in the usually-kana inquiry and ascertainment families.",
    },
    "rui": {
        "entry": "1957080", "reading": "るい", "sense": 1,
        "claim": "The noun has trouble, harmful-effect and involvement glosses; used as recognition only.",
    },
    "limits": "Pinned full-family and attributed author web evidence. No native-speaker, device, arbitrary-pool or independent fresh-source claim.",
}
ledger["status"] = "Review corrections authored; confirmation pending"
for path, value in ((ledger_path, ledger), (selection_path, selection), (external_path, external)):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
payload = (expansion / "families.xml").read_bytes()
(root / "docs/n1-sources/batch-186-jmdict.xml").write_bytes(payload)
print(json.dumps({
    "initialSnapshot": initial, "changedArticles": len(changed), "completeFamilies": 218,
    "addedDirectPairs": len(pairs), "xmlSha256": hashlib.sha256(payload).hexdigest(),
    "runtimePublished": False,
}))
