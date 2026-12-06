"""Verify exact shared text, complete families and every catalog row before dispatch."""
from pathlib import Path
import copy
import io
import tarfile
import yaml

F = Path(__file__).parent
source = (F / "b203_verify_packets.py").read_text("utf-8").split("assert counts ==", 1)[0]
source = source.replace("b203", "b204").replace("B203", "B204")
source = source.replace("4dceeea9541e674633d5a7419694160651a6a6b7", "33545cd8713e21c077d80b8c9db8cc82700bb4ff")
exec(compile(source, "B204 shared-text verifier", "exec"))
assert counts == {"common": 12, "reused": 6, "comparison": 139}
original = {
    e.findtext("ent_seq"): ET.canonicalize(ET.tostring(e, encoding="unicode"), strip_text=True)
    for e in ET.fromstring(git_blob("docs/n1-sources/batch-204-jmdict.xml"))
}
complete = ET.fromstring("<JMdict>" + joined(common, "primary") + joined(common, "families") + "</JMdict>")
reconstructed = {}
for entry in complete:
    eid = entry.findtext("ent_seq")
    assert eid not in reconstructed, eid
    reconstructed[eid] = ET.canonicalize(ET.tostring(entry, encoding="unicode"), strip_text=True)
assert reconstructed == original and len(original) == 127
expected_catalogs = {"kanji": {}, "words": {}}
with tarfile.open(fileobj=io.BytesIO(subprocess.check_output(["git", "archive", SNAPSHOT]))) as archive:
    for member in archive:
        category = member.name.split("/")[0]
        if category not in expected_catalogs or not member.name.endswith(".md") or not member.isfile():
            continue
        meta = yaml.safe_load(archive.extractfile(member).read().decode("utf-8").split("---", 2)[1])
        selected = {k: meta[k] for k in ("kanji" if category == "kanji" else "word",
                    "reading", "title", "type", "jlpt", "tags", "distractors", "quiz_exclusions")
                    if k in meta}
        expected_catalogs[category][member.name] = {"path": member.name, **selected}


def check_catalog(rows, reference):
    observed = {}
    for row in rows:
        assert row["path"] not in observed, row["path"]
        observed[row["path"]] = row
    assert observed == reference


actual_catalogs = {}
for category in ("kanji", "words"):
    rows = [json.loads(line) for line in joined(common, "catalog-" + category).splitlines() if line.strip()]
    check_catalog(rows, expected_catalogs[category])
    actual_catalogs[category] = rows
assert {k: len(v) for k, v in actual_catalogs.items()} == {"kanji": 2039, "words": 5801}

rejected = []
row = dict(json.loads((common / "inventory.json").read_bytes())["snapshot.txt"])
row["sha256"] = "0" * 64
try:
    check_file(common / "snapshot.txt", row)
except AssertionError:
    rejected.append("stale-inventory-hash")
else:
    raise AssertionError("Stale inventory accepted")
missing = sections(joined(common, "common"))
del missing[state["commonNewArticles"][-1]]
try:
    check_articles(missing, state["commonNewArticles"])
except AssertionError:
    rejected.append("missing-shared-article")
else:
    raise AssertionError("Incomplete shared sample accepted")
for label, rows in (
    ("missing-primary-catalog-row", actual_catalogs["words"][:-1]),
    ("changed-primary-quiz-label", copy.deepcopy(actual_catalogs["words"])),
):
    if label == "changed-primary-quiz-label":
        rows[0]["title"] = "not the committed label"
    try:
        check_catalog(rows, expected_catalogs["words"])
    except AssertionError:
        rejected.append(label)
    else:
        raise AssertionError(label + " accepted")
record = {
    "snapshot": SNAPSHOT, "contentVersion": "5026189a7eeb2065",
    "packets": inventories, "completeArticleCounts": counts, "completeDictionaryFamilies": 127,
    "catalogRowsComparedWithGit": {k: len(v) for k, v in actual_catalogs.items()},
    "negativeControlsRejected": rejected,
    "articleComparison": "Complete Git text with LF and terminal-whitespace normalization only; separate article bindings preserve raw Git and canonical manifest hashes.",
    "limits": "Content and evidence delivery/integrity checks, not independent linguistic review, complete catalog comprehension, native/phone acceptance or publication.",
}
out = F / "b204-review-packet-verification.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(record, ensure_ascii=False, indent=2))
