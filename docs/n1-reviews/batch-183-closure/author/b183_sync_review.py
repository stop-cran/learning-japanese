"""Preserve original evidence and synchronize the bounded B183 corrections."""
import difflib
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b183-panel-state.json").read_bytes())
initial = state["snapshot"]
folder = root / "docs/n1-sources"
ledger_path = folder / "batch-183-progress.json"
ledger = json.loads(ledger_path.read_bytes())
preserved = files / "b183-before-review-corrections"


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
         "-c", "core.autocrlf=false", *args])


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


assert git("rev-parse", "HEAD").decode().strip() == initial
assert not git("diff", "--cached", "--name-only").strip()
assert not preserved.exists() and "reviewCorrections" not in ledger["sources"]
changed = git("diff", "--name-only", initial, "--", "kanji", "words").decode().splitlines()
assert len(changed) == 9
for name in changed:
    old = yaml.safe_load(git("show", initial + ":" + name).decode().split("---", 2)[1])
    new = yaml.safe_load((root / name).read_text("utf-8").split("---", 2)[1])
    assert old == new, name
paths = git("diff", "--name-only", ledger["baseCommit"], initial).decode().splitlines()
assert len(paths) == 69
payloads = [("runtime/" + name, git("show", initial + ":" + name)) for name in paths]
proofs = (
    "b183-local-proofs.json", "b183-reverse-kanji.json", "b183-word-reading-proof.json",
    "b183-meaning-regressions.json", "b183-kanji-meaning-proof.json",
    "b183-blind-regression.json", "b183-native-source.json",
    "b183-meaning-label-dossier.json", f"b183-manifest-{initial[:12]}.json",
    f"b183-package-check-{initial[:12]}.txt",
)
payloads += [("proofs/" + name, (files / name).read_bytes()) for name in proofs]
for directory in ("b183-gates-prefreeze", "b183-gates-review-supplement"):
    payloads += [(directory + "/" + p.name, p.read_bytes())
                 for p in sorted((files / directory).iterdir()) if p.is_file()]
captured = {}
for name, data in payloads:
    target = preserved / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    captured[name] = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
save(preserved / "binding.json", {
    "snapshot": initial,
    "runtimeSource": "Exact initial committed blobs, not the already edited working tree.",
    "files": captured,
})

reused = {row["article"] for row in ledger["changedReusedPassages"]}
assert len(reused) == 24
passages = []
for name in sorted(reused):
    before_bytes = git("show", ledger["baseCommit"] + ":" + name)
    before = before_bytes.decode("utf-8").replace("\r\n", "\n")
    after = (root / name).read_text("utf-8")
    old, new = before.split("\n\n"), after.split("\n\n")
    operations = [row for row in difflib.SequenceMatcher(a=old, b=new, autojunk=False).get_opcodes()
                  if row[0] != "equal"]
    if any(kind != "replace" for kind, *_ in operations):
        passages.append({"article": name, "before": before, "after": after})
    else:
        rebuilt = before
        for _, a, b, c, d in operations:
            previous, following = "\n\n".join(old[a:b]), "\n\n".join(new[c:d])
            assert previous and rebuilt.count(previous) == 1, name
            passages.append({"article": name, "before": previous, "after": following})
            rebuilt = rebuilt.replace(previous, following, 1)
        assert rebuilt == after, name
    style = "\r\n" if b"\r\n" in before_bytes else "\n"
    (root / name).write_bytes(after.replace("\n", style).encode("utf-8"))
ledger["changedReusedPassages"] = passages

selection_path = folder / "batch-183-jmdict-selection.json"
selection = json.loads(selection_path.read_bytes())
assert len(selection["entryIds"]) == 200 and "1642800" not in selection["entryIds"]
selection["entryIds"] = sorted(selection["entryIds"] + ["1642800"])
selection["requestedForms"]["寝ぼけ眼"] = ["1642800"]
selection["inspection"].update(completeFamiliesRead=201, reviewExpansionPartsFullyRead=1)
selection["limits"] = (
    "All 201 complete families inspected: eight initial parts, one author expansion and the "
    "one-family review comparison 1642800. No-match queries are not assertions of nonexistence.")
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

xml = extract((files / "n1-inputs/JMdict_e.gz").read_bytes(),
              pinned_hash("continuation-20261201"), selection["entryIds"])
assert len(ET.fromstring(xml)) == 201
(folder / "batch-183-jmdict.xml").write_bytes(xml)
save(selection_path, selection)

receipts = {
    "https://www.kanjipedia.jp/kotoba/0007189200": {
        "heading": "瞭らか", "shortQuote": "△瞭らか\n\nあき－らか",
        "expectedSha256": "db05e807c17c81508fee35ad36a82196da6412ad1dfd33a42f8f3abec0e9c3ca",
    },
    "https://www.kanjipedia.jp/kotoba/0005867500": {
        "heading": "眉間", "shortQuote": "参考「ビカン」とも読む。",
        "expectedSha256": "d75d835737d7feec4714169ce79c27b73209d071c6b073ddb2d9451856f85905",
    },
    "https://www.kanjipedia.jp/kotoba/0001162900": {
        "heading": "眼 (まなこ)", "shortQuote": "「寝ぼけ―で歩くな」",
        "expectedSha256": "ba50fe0bdb36d703be0d17716b078a79b8a673e70a7b56962fab20ffcbab2deb",
    },
}
starts, verified = {}, {}
for line in (files.parent / "events.jsonl").open(encoding="utf-8-sig"):
    event = json.loads(line)
    data = event.get("data", {})
    if event.get("type") == "tool.execution_start" and data.get("toolName") == "web_fetch":
        url = data.get("arguments", {}).get("url")
        if url in receipts:
            starts[data["toolCallId"]] = (url, event["timestamp"])
    elif event.get("type") == "tool.execution_complete" and data.get("toolCallId") in starts:
        url, timestamp = starts[data["toolCallId"]]
        text = data.get("result", {}).get("content", "")
        digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
        expected = receipts[url]
        if digest == expected["expectedSha256"]:
            assert data["success"] and expected["shortQuote"] in text
            verified[url] = {
                "url": url, "heading": expected["heading"], "shortQuote": expected["shortQuote"],
                "authorFetchTimestamp": timestamp, "toolResultSha256": digest,
                "provenance": "Short clause recovered from the previously successful authorized author fetch; not a new reviewer fetch.",
            }
assert set(verified) == set(receipts)
external_path = folder / "batch-183-external-evidence.json"
external = json.loads(external_path.read_bytes())
external["reviewSourceClauses"] = list(verified.values())
external["reviewDictionaryComparison"] = {
    "entry": "1642800", "completeFamilyInspected": True,
    "selectedSpelling": "寝ぼけ眼", "reading": "ねぼけまなこ",
    "note": "The alternate ねとぼけまなこ reading and 寝惚けまなこ spelling are search-only. No new word card or reading key is added.",
}
save(external_path, external)
ledger["sources"]["dictionaryChecks"] = (
    "All 201 complete families read: eight initial parts, one author expansion, and the complete "
    "寝ぼけ眼 comparison family 1642800. Restrictions and sense-local flags inspected; existing "
    "identities/levels and source pins preserved. No-match queries do not prove nonexistence.")
ledger["sources"]["reviewCorrections"] = {
    "initialSnapshot": initial, "state": "Original-reviewer confirmations pending.",
    "changedArticles": changed, "selectorMetadataUnchanged": True,
    "focusNote": "Name both 点 and 眉 now present in 焦's common words.",
    "eyeExample": "Remove the unsupported free-use まなこ model and retain the dictionary-attested 寝ぼけ眼 expression. This does not claim that every free use of まなこ is incorrect.",
    "sourceOnly": "Correct above/below navigation and remove contributor query/priority jargon from 睦 and 瞭.",
    "glassClarification": "The original no-split warning already concerned ガラス, so しょうし does not invalidate it. Add a bounded clarification of the separate dictionary reading on 硝, 子 and ガラス without a new card or primary identity.",
    "polish": "Remove an unnecessary historical-only framing around 皇子/みこ; clarify the long しょう before えん in 硝煙.",
    "sourceAccess": "Original reviewers could not fetch public pages. Short verified clauses from earlier authorized author fetches and the complete comparison family are supplied for confirmation, not called independent fresh access.",
    "quizCoverage": "GPT's initial consequential limits include denied reads whose requested paths omitted the packet directory. Confirmation must use its exact directory and inspect the complete unchanged semantic and reverse evidence; no permission expansion is required.",
    "limits": "Earlier selector probes carry forward only after exact metadata equality checks. No native/device or whole-set acceptance.",
}
save(ledger_path, ledger)
print(json.dumps({"preservedRuntimePaths": len(paths), "capturedFiles": len(captured),
                  "changedArticles": len(changed), "families": 201,
                  "selectorMetadataUnchanged": True, "sourceClauses": len(verified)}))
