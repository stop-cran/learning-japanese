"""Synchronize the seven bounded B190 corrections and their exact evidence."""
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
initial = json.loads((files / "b190-panel-state.json").read_bytes())["snapshot"]


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args])


assert initial == "b5c7955c2f3854b0449bcbd9271ca4828701a323"
assert git("rev-parse", "HEAD").decode().strip() == initial
changed = git("diff", "--name-only", "--", "kanji", "words").decode().splitlines()
expected_articles = {
    "kanji/藩.md", "kanji/虐.md", "kanji/虞.md", "kanji/褐.md",
    "words/平衡.md", "words/衰える.md", "words/藩主.md",
}
assert set(changed) == expected_articles, changed
header_changes = {
    "words/藩主.md": ("quiz_exclusions: []", "quiz_exclusions: [諸侯]"),
    "words/衰える.md": (
        "quiz_exclusions: [衰退, 低下, 下降]",
        "quiz_exclusions: [衰退, 低下, 下降, しぼむ]",
    ),
}
for name in changed:
    before = git("show", initial + ":" + name).decode().replace("\r\n", "\n").split("---", 2)[1]
    after = (root / name).read_text("utf-8").split("---", 2)[1]
    if name in header_changes:
        old, new = header_changes[name]
        assert before.count(old) == 1
        before = before.replace(old, new)
    assert before == after, name

source_dir = root / "docs/n1-sources"
ledger_path = source_dir / "batch-190-progress.json"
selection_path = source_dir / "batch-190-jmdict-selection.json"
external_path = source_dir / "batch-190-external-evidence.json"
xml_path = source_dir / "batch-190-jmdict.xml"
ledger = json.loads(ledger_path.read_bytes())
selection = json.loads(selection_path.read_bytes())
external = json.loads(external_path.read_bytes())
expansion = files / "b190-review-evidence/dictionary-expansion"
new_selection = json.loads((expansion / "selection.json").read_bytes())
payload = (expansion / "families.xml").read_bytes()
families = [
    {entry.findtext("ent_seq"): ET.tostring(entry, encoding="utf-8")
     for entry in ET.fromstring(raw)}
    for raw in (xml_path.read_bytes(), payload)
]
assert len(families[0]) == len(selection["entryIds"]) == 175
assert len(families[1]) == len(new_selection["entryIds"]) == 177
assert set(families[1]) - set(families[0]) == {"1344250", "1427460"}
assert all(value == families[1][key] for key, value in families[0].items())
assert "reviewCorrections" not in ledger["sources"]

selection["entryIds"] = new_selection["entryIds"]
selection["requestedForms"].update(new_selection["newForms"])
selection["inspection"].update(completeFamiliesRead=177, reviewExpansionPartsFullyRead=1)
selection["limits"] = (
    "All177 complete pinned families inspected:175 before initial review and two review-added "
    "comparison families. Original families and inspection records preserved. No-match forms "
    "are discovery limits, not absence claims. No frequency or native acceptance claim."
)
ledger["sources"]["dictionaryChecks"] += (
    " Review reconciliation additionally inspected complete comparison families1344250/諸侯 "
    "and1427460/しぼむ, rechecked primary1481780/藩主 and1372430/衰える, and read both "
    "actual comparison articles. The corrected evidence set contains177 complete families."
)
for row in ledger["wordQuizAudit"]["directExclusions"]:
    if row["word"] == "藩主":
        assert row["exclude"] == []
        row["exclude"].append("諸侯")
    elif row["word"] == "衰える":
        assert row["exclude"] == ["衰退", "低下", "下降"]
        row["exclude"].append("しぼむ")
pairs = {tuple(sorted((row["word"], other)))
         for row in ledger["wordQuizAudit"]["directExclusions"] for other in row["exclude"]}
assert len(pairs) == 44, len(pairs)
ledger["wordQuizAudit"]["evidence"] += (
    " Initial review established two additional reachable overlaps:藩主/諸侯 (feudal lord[s]) "
    "and衰える/しぼむ (wither). Their complete families support direct protections, not "
    "unrestricted substitution. Corrected directional/full/partial-pool proofs remain pending."
)
observations = json.loads((files / "b190-review-source-observations.json").read_bytes())
ledger["sources"]["reviewCorrections"] = {
    "initialSnapshot": initial,
    "status": "Authored; corrected validation and original-reviewer confirmation pending.",
    "changedArticles": changed,
    "meaningPairs": [["藩主", "諸侯"], ["衰える", "しぼむ"]],
    "selectorHeaderChanges": {
        name: {"before": before, "after": after}
        for name, (before, after) in header_changes.items()
    },
    "meaningSafety": (
        "Add two direct exclusion edges and precise source-backed comparisons. Preserve all "
        "titles, readings, levels and existing edges. Equal English labels already block the "
        "separate均衡/バランス fixture before explicit exclusions; retain that distinction."
    ),
    "attribution": (
        "Direct lexical evidence identifiesカチ as go-on and supplies衷心's existing short "
        "model. Clarify褐's classification and preserve the valid衷心 learner attribution. "
        "藩's formation and separate enclosure sense no longer imply unsupported chronology."
    ),
    "comprehensibility": (
        "Shorten虞's repetitive rows, correct the directional pointer and retain every raw "
        "reading and explicit no-verified-written-example boundary. Remove平衡's unexplained "
        "street analogy. Explain虐める's actualいじ/める allocation and recognition-only use."
    ),
    "sourceOnlyContract": observations["sourceOnlyContract"],
    "coverageDisposition": (
        "Author proposes resolving the apparent source-only coverage conflict under the "
        "existing qualified-explanation contract. GPT must adjudicate against both applicable "
        "instruction passages. The lexical uses remain unverified and unpracticed; no invented "
        "虜/とりく or虞-written verbs, removed metadata, new exception or policy edit."
    ),
    "unchangedBoundaries": (
        "Only two quiz_exclusions front-matter lines change. All remaining header bytes after "
        "line-ending normalization, ten membership rows,25 reading dispositions,14 selected "
        "rows/keys,32 reciprocal mappings and prior175 complete families are preserved."
    ),
    "reviewProcess": (
        "All actual requested/dispatch/response families and28 complete shared-article returns "
        "verified. GPT/Grok initial passes are serial. Claude's seven batched responses, max3 "
        "concurrent calls, are preserved as noncompliant and require full serial correctness "
        "replay. Initial reports and access failures remain unchanged; denied targets are not "
        "retried and permissions are not expanded."
    ),
    "limits": (
        "Author reconciliation, not independent closure. Optional expansion is not a defect "
        "quota. One raw conservative fallback-onlyサイ diagnostic remains separately reconciled; "
        "legacy lint is not relabelled green. No arbitrary-pool, native or device approval."
    ),
}
external["reviewSourceEvidence"] = {
    "inspected": "2026-12-03",
    "newDictionaryFamilies": new_selection["newForms"],
    "completeAddedFamiliesRead": 2,
    "completeCombinedFamilies": 177,
    "source": "review-evidence/dictionary-expansion/families.xml",
    "freshObservations": observations["observations"],
    "sourceOnlyContract": observations["sourceOnlyContract"],
    "senseChecks": {
        "藩主/諸侯": "1481780 includes feudal lord/daimyo;1344250 includes feudal lords/barons/princes. A bare Japanese quiz prompt does not impose an English number distinction.",
        "衰える/しぼむ": "1372430 includes wither;1427460 includes wither/wilt and loss of fullness/deflation. Full-sentence differences do not disambiguate their bare quiz labels.",
    },
    "deniedUrlsNotRetried": [
        "https://www.kanjipedia.jp/kotoba/0005783900",
        "https://www.kanjipedia.jp/kanji/0003747300",
        "https://jisho.org/search/%E5%B9%B3%E8%A1%8C%20%E5%B9%B3%E8%A1%A1",
    ],
    "limits": observations["limits"],
}
ledger["status"] = "Review corrections authored; confirmation pending"
for path, value in ((ledger_path, ledger), (selection_path, selection), (external_path, external)):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
xml_path.write_bytes(payload)
print(json.dumps({
    "initialSnapshot": initial, "changedArticles": len(changed),
    "changedSelectorHeaders": len(header_changes), "completeFamilies": 177,
    "directWordPairs": len(pairs), "xmlSha256": hashlib.sha256(payload).hexdigest(),
    "runtimePublished": False,
}))
