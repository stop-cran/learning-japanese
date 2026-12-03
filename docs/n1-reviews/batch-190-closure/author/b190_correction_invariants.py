"""Bind the two selector-edge changes and otherwise preserved B190 identities."""
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

files = Path(__file__).parent
freeze = json.loads((files / "b190-correction-freeze.json").read_bytes())
initial, candidate = freeze["initial"], freeze["candidate"]


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args])


assert git("rev-parse", "HEAD").decode().strip() == candidate
assert not git("status", "--porcelain").strip()
ledgers = [json.loads(git("show", ref + ":docs/n1-sources/batch-190-progress.json"))
           for ref in (initial, candidate)]
fields = (
    "baseCommit", "membership", "supportMappings", "supplementaryMappings",
    "requiredReciprocalPairs", "readingDispositions", "curatedProjection",
    "changedReusedPassages", "reusedDistractorChanges", "quizAudit",
    "kanjiQuizAudit", "accounting",
)
for field in fields:
    assert ledgers[0][field] == ledgers[1][field], field
edges = [
    {tuple(sorted((row["word"], other)))
     for row in ledger["wordQuizAudit"]["directExclusions"] for other in row["exclude"]}
    for ledger in ledgers
]
assert len(edges[0]) == 42 and len(edges[1]) == 44
assert edges[0] <= edges[1]
assert edges[1] - edges[0] == {
    tuple(sorted(pair)) for pair in (("藩主", "諸侯"), ("衰える", "しぼむ"))
}
changed = git("diff", "--name-only", initial, candidate, "--", "kanji", "words").decode().splitlines()
corrections = ledgers[1]["sources"]["reviewCorrections"]
assert len(changed) == 7 and changed == corrections["changedArticles"]
header_changes = corrections["selectorHeaderChanges"]
assert set(header_changes) == {"words/藩主.md", "words/衰える.md"}
headers = {}
for name in changed:
    raw = [git("show", ref + ":" + name) for ref in (initial, candidate)]
    frontmatter = [value.replace(b"\r\n", b"\n").split(b"---", 2)[1] for value in raw]
    expected = frontmatter[0]
    if name in header_changes:
        before, after = (header_changes[name][key].encode() for key in ("before", "after"))
        assert expected.count(before) == 1
        expected = expected.replace(before, after)
    assert expected == frontmatter[1], name
    headers[name] = {
        "initialSha256": hashlib.sha256(frontmatter[0]).hexdigest(),
        "candidateSha256": hashlib.sha256(frontmatter[1]).hexdigest(),
        "changed": frontmatter[0] != frontmatter[1],
    }
families = [{e.findtext("ent_seq"): ET.tostring(e, encoding="utf-8")
             for e in ET.fromstring(git("show", ref + ":docs/n1-sources/batch-190-jmdict.xml"))}
            for ref in (initial, candidate)]
assert len(families[0]) == 175 and len(families[1]) == 177
assert set(families[1]) - set(families[0]) == {"1344250", "1427460"}
assert all(value == families[1][key] for key, value in families[0].items())
external = [json.loads(git("show", ref + ":docs/n1-sources/batch-190-external-evidence.json"))
            for ref in (initial, candidate)]
assert all(value == external[1][key] for key, value in external[0].items())
manifests = [json.loads(git("show", ref + ":manifest.json")) for ref in (initial, candidate)]
assert set(manifests[0]["files"]) == set(manifests[1]["files"])
changed_hashes = sorted(name for name, value in manifests[0]["files"].items()
                        if value != manifests[1]["files"][name])
assert changed_hashes == changed, changed_hashes
record = {
    "initial": initial, "candidate": candidate,
    "unchangedLedgerFields": list(fields), "changedArticles": changed,
    "headerSha256": headers, "changedRuntimeHashes": changed_hashes,
    "selectorHeaderChanges": header_changes,
    "initialWordPairs": 42, "candidateWordPairs": 44,
    "addedPairs": sorted(edges[1] - edges[0]),
    "initialFamilies": 175, "candidateFamilies": 177,
    "addedFamilies": ["1344250", "1427460"],
    "existingFamiliesBytePreservedAfterXmlParsing": True,
    "existingExternalEvidenceValuesPreserved": True,
    "limits": "Exact identity and selector-input boundaries, not linguistic approval or native execution.",
}
(files / "b190-correction-invariants.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"candidate": candidate, "changedArticles": len(changed),
                  "changedHeaders": len(header_changes), "addedFamilies": 2,
                  "addedWordPairs": 2}))
