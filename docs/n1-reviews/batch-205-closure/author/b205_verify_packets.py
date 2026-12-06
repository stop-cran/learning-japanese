"""Reconstruct the shared sample, full dictionary entries and unfiltered catalogs."""
from pathlib import Path
import copy
import io
import tarfile
import yaml

F = Path(__file__).parent
source = (F / "b203_verify_packets.py").read_text("utf-8").split("assert counts ==", 1)[0]
source = source.replace("b203", "b205").replace("B203", "B205")
source = source.replace("4dceeea9541e674633d5a7419694160651a6a6b7", "1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1")
exec(compile(source, "B205 shared text and inventory verification", "exec"))
assert counts == {"common": 13, "reused": 4, "comparison": 125}
original = {
    e.findtext("ent_seq"): ET.canonicalize(ET.tostring(e, encoding="unicode"), strip_text=True)
    for e in ET.fromstring(git_blob("docs/n1-sources/batch-205-jmdict.xml"))
}
complete = ET.fromstring("<JMdict>" + joined(common, "primary") + joined(common, "families") + "</JMdict>")
reconstructed = {}
for entry in complete:
    eid = entry.findtext("ent_seq")
    assert eid not in reconstructed
    reconstructed[eid] = ET.canonicalize(ET.tostring(entry, encoding="unicode"), strip_text=True)
assert reconstructed == original and len(original) == 130
scope = json.loads(joined(common, "catalog-scope"))
expected = {"kanji": {}, "words": {}}
with tarfile.open(fileobj=io.BytesIO(subprocess.check_output(["git", "archive", SNAPSHOT]))) as archive:
    for member in archive:
        category = member.name.split("/")[0]
        if category not in expected or not member.name.endswith(".md") or not member.isfile():
            continue
        meta = yaml.safe_load(archive.extractfile(member).read().decode("utf-8").split("---", 2)[1])
        selected = {k: meta[k] for k in scope["projectedFields"][category] if k in meta}
        expected[category][member.name] = {"path": member.name, **selected}

def check_catalog(rows, reference):
    observed = {}
    for row in rows:
        assert row["path"] not in observed
        observed[row["path"]] = row
    assert observed == reference

actual = {}
for category in ("kanji", "words"):
    rows = [json.loads(line) for line in joined(common, "catalog-" + category).splitlines() if line.strip()]
    check_catalog(rows, expected[category])
    actual[category] = rows
assert {k: len(v) for k, v in actual.items()} == {"kanji": 2045, "words": 5808}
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
for label, rows in (("missing-primary-catalog-row", actual["words"][:-1]),
                    ("changed-primary-quiz-label", copy.deepcopy(actual["words"]))):
    if label == "changed-primary-quiz-label":
        rows[0]["title"] = "not the committed label"
    try:
        check_catalog(rows, expected["words"])
    except AssertionError:
        rejected.append(label)
    else:
        raise AssertionError(label + " accepted")
for p in common.glob("scope-*.txt"):
    assert '"untaggedJustification":' not in p.read_text("utf-8")
    assert '"reason":' not in p.read_text("utf-8")
record = {
    "snapshot": SNAPSHOT, "contentVersion": "e43c81ed1ef15980",
    "packets": inventories, "completeArticleCounts": counts,
    "completeDictionaryFamilies": 130,
    "catalogRowsComparedWithGit": {k: len(v) for k, v in actual.items()},
    "negativeControlsRejected": rejected,
    "articleComparison": "Complete Git text with LF and terminal-whitespace normalization only; separate article bindings preserve raw Git and canonical manifest hashes.",
    "limits": "Content/evidence delivery integrity, not a linguistic review, complete catalog comprehension, native/device acceptance or publication."
}
out = F / "b205-review-packet-verification.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(record, ensure_ascii=False, indent=2))
