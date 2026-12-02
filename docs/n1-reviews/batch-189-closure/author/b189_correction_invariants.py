"""Bind the prose-only correction claim to both exact committed snapshots."""
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

files = Path(__file__).parent
freeze = json.loads((files / "b189-correction-freeze.json").read_bytes())
initial, candidate = freeze["initial"], freeze["candidate"]


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args])


assert git("rev-parse", "HEAD").decode().strip() == candidate
assert not git("status", "--porcelain").strip()
ledgers = [json.loads(git("show", ref + ":docs/n1-sources/batch-189-progress.json"))
           for ref in (initial, candidate)]
fields = (
    "baseCommit", "membership", "supportMappings", "supplementaryMappings",
    "requiredReciprocalPairs", "readingDispositions", "curatedProjection",
    "changedReusedPassages", "reusedDistractorChanges", "quizAudit", "wordQuizAudit",
    "kanjiQuizAudit", "accounting",
)
for field in fields:
    assert ledgers[0][field] == ledgers[1][field], field
changed = git("diff", "--name-only", initial, candidate, "--", "kanji", "words").decode().splitlines()
assert len(changed) == 13 and changed == ledgers[1]["sources"]["reviewCorrections"]["changedArticles"]
headers = {}
for name in changed:
    raw = [git("show", ref + ":" + name) for ref in (initial, candidate)]
    frontmatter = [value.replace(b"\r\n", b"\n").split(b"---", 2)[1] for value in raw]
    assert frontmatter[0] == frontmatter[1], name
    headers[name] = hashlib.sha256(frontmatter[0]).hexdigest()
families = [{e.findtext("ent_seq"): ET.tostring(e, encoding="utf-8")
             for e in ET.fromstring(git("show", ref + ":docs/n1-sources/batch-189-jmdict.xml"))}
            for ref in (initial, candidate)]
assert len(families[0]) == 209 and len(families[1]) == 211
assert set(families[1]) - set(families[0]) == {"1293780", "2004710"}
assert all(value == families[1][key] for key, value in families[0].items())
manifests = [json.loads(git("show", ref + ":manifest.json")) for ref in (initial, candidate)]
assert set(manifests[0]["files"]) == set(manifests[1]["files"])
changed_hashes = sorted(name for name, value in manifests[0]["files"].items()
                        if value != manifests[1]["files"][name])
assert changed_hashes == changed, changed_hashes
record = {
    "initial": initial, "candidate": candidate,
    "unchangedLedgerFields": list(fields), "changedArticles": changed,
    "unchangedHeaderSha256": headers, "changedRuntimeHashes": changed_hashes,
    "initialFamilies": 209, "candidateFamilies": 211,
    "addedFamilies": ["1293780", "2004710"],
    "existingFamiliesBytePreservedAfterXmlParsing": True,
    "limits": "Exact identity and selector-input preservation, not linguistic approval or native execution.",
}
(files / "b189-correction-invariants.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"candidate": candidate, "changedArticles": len(changed),
                  "changedHeaders": 0, "addedFamilies": 2}))
