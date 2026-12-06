"""Extend the generated source ledger without changing earlier evidence packets."""
from pathlib import Path
from collections import Counter
import hashlib
import json
import re
import zipfile
import xml.etree.ElementTree as ET

ROOT, F = Path.cwd(), Path(__file__).parent
folder = ROOT / "docs" / "n1-sources"
selection_path = folder / "batch-205-lexical-selection.json"
ledger_path = folder / "batch-205-progress.json"
xml_path = folder / "batch-205-jmdict.xml"
context = F / "b205-fallback-context-v1"
cases_path = F / "b205-word-cases-v2.json"
report_dir = F / "b205-native-words-v2" / "meaning-pre-guards-v2"
selection = json.loads(selection_path.read_bytes())
ledger = json.loads(ledger_path.read_bytes())
inventory = json.loads((context / "inventory.json").read_bytes())
cases = json.loads(cases_path.read_bytes())
native = json.loads((report_dir / "report.json").read_bytes())
assert native["exitCode"] == 1 and native["contentVersion"] == "9c9e1de8e63ddc91"
assert "Literal B205 word-meaning pairs appeared together: 7178" in (report_dir / "stderr.txt").read_text("utf-8")
assert len(selection["entryIds"]) == 120
assert hashlib.sha256(xml_path.read_bytes()).hexdigest() == inventory["basePacketSha256"]
assert "meaningFallbackScreen" not in ledger

archive = F / "b205-before-meaning-guards-v1.zip"
assert not archive.exists()
with zipfile.ZipFile(archive, "x", zipfile.ZIP_DEFLATED) as z:
    for path in sorted(folder.glob("batch-205-*")):
        z.write(path, path.relative_to(ROOT).as_posix())
    z.write(ROOT / "manifest.json", "manifest.json")
    for path in sorted((F / "b205-draft-v1").rglob("*")):
        if path.is_file():
            relative = path.relative_to(F / "b205-draft-v1")
            assert path.read_bytes().replace(b"\r\n", b"\n") == ROOT.joinpath(relative).read_bytes().replace(b"\r\n", b"\n")
            z.write(path, relative.as_posix())

raw = xml_path.read_text("utf-8")
originals = {ET.fromstring(text).findtext("ent_seq"): text
             for text in re.findall(r"<entry>.*?</entry>", raw, re.S)}
assert set(originals) == set(selection["entryIds"])
entries = dict(originals)
for identity in inventory["additionalFamilyIds"]:
    entry_raw = (context / (identity + ".xml")).read_bytes()
    text = entry_raw.decode().strip()
    assert ET.fromstring(text).findtext("ent_seq") == identity and identity not in entries
    entries[identity] = text
    selection["familyBindings"][identity] = {
        "sha256": hashlib.sha256(entry_raw).hexdigest(),
        "bytes": len(entry_raw), "role": "complete-fallback-comparison-family",
        "hashScope": "Exact full extracted entry file, including its original trailing whitespace.",
    }
ids = sorted(entries, key=int)
assert len(ids) == 130
new_xml = "<JMdict>\n" + "\n".join(entries[i] for i in ids) + "\n</JMdict>\n"
selection["entryIds"] = ids
selection["xmlSha256"] = hashlib.sha256(new_xml.encode()).hexdigest()
checks = selection["inspection"]
assert checks["completeFamiliesRead"] == 120
checks.update({
    "completeFamiliesRead": 130, "knownCompleteFamiliesRead": ids,
    "scope": "93 full target families, 24 original comparison families, three label/table families and ten fallback-comparison families were read in full. All 38 distinct corresponding comparison articles were read completely. The 1,103-label fallback screen is not a full-family review of those 1,103 candidates or an independent review.",
})
ledger["sources"]["dictionaryChecks"] = checks
for row in ledger["wordQuizAudit"]["directExclusions"]:
    row["exclude"] = cases["directGuards"][row["word"]]
partial = Counter()
full = 0
for line in (report_dir / "stdout.tsv").read_text("utf-8").splitlines():
    fields = line.split("\t")
    if fields[0] == "partial" and int(fields[7]):
        partial[(fields[1], fields[2])] += int(fields[7])
    elif fields[0] == "full":
        full += int(fields[5])
assert len(partial) == 9 and set(partial.values()) == {768}
assert sum(partial.values()) == 6912 and full == 266
screen = {
    "status": "author-adjudicated-conservative-direct-guards; independent review pending",
    "scope": "All 1,103 distinct fallback labels in the corrected V2 projection were read. Ten additional complete peer articles and all ten applicable complete pinned peer families were read; four focal families were rechecked. The full raw word_quiz log was not read end to end.",
    "initialCorpusContentVersion": native["contentVersion"],
    "projectionSha256": hashlib.sha256((F / "b205-author-meaning-tier-compact-v2.txt").read_bytes()).hexdigest(),
    "inventorySha256": hashlib.sha256((F / "b205-author-meaning-tier-inventory-v2.json").read_bytes()).hexdigest(),
    "additionalSourceInventory": inventory,
    "decisions": cases,
    "preChangeNativeEvidence": {
        "reportSha256": hashlib.sha256((report_dir / "report.json").read_bytes()).hexdigest(),
        "stdoutSha256": native["stdoutSha256"], "stderrSha256": native["stderrSha256"],
        "resultLines": native["resultLines"], "exitCode": 1,
        "partialPairFailures": [{"pair": list(pair), "draws": count} for pair, count in sorted(partial.items())],
        "partialFailures": 6912, "fullPoolFailures": 266,
        "meaning": "Real native reachability of the literal author-specified pairs; this alone does not establish semantic ambiguity.",
    },
    "priorArtifacts": {
        "candidateAndSourceArchiveSha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
        "nativeHarnessArchiveSha256": hashlib.sha256((F / "b205-native-word-harness-v1.zip").read_bytes()).hexdigest(),
        "old28PairCasesSha256": hashlib.sha256((F / "b205-word-cases.json").read_bytes()).hexdigest(),
        "new37PairCasesSha256": hashlib.sha256(cases_path.read_bytes()).hexdigest(),
        "original120FamilyPacketSha256": inventory["basePacketSha256"],
        "preservation": "The original source packet and reports remain archived. Original 120 entry elements are byte-preserved inside the expanded packet; only inter-entry wrapper whitespace is regenerated.",
    },
    "limits": [
        "These nine direct safeguards are not a claim of free lexical or grammatical interchangeability.",
        "No transitive closure, corpus-wide linguistic certification or independent reviewer approval.",
        "Retained article metadata, frozen source fields, selected readings and primary word identities are unchanged.",
        "The separate V1 label-inventory empty-heading error and V2 correction remain preserved.",
    ],
}
ledger["meaningFallbackScreen"] = screen
for path, value in ((selection_path, selection), (ledger_path, ledger),
                    (folder / "batch-205-meaning-fallback-review.json", screen)):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
xml_path.write_text(new_xml, "utf-8", newline="\n")
print(json.dumps({"completeFamilies": len(ids), "comparisonArticles": 38,
                  "uniqueDirectPairs": cases["uniquePairCount"], "preGuardFailures": 7178,
                  "originalEntriesPreserved": len(originals)}, ensure_ascii=False))
