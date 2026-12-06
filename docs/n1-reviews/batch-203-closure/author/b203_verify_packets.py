"""Verify complete shared samples and exact inventories before dispatch."""
import hashlib
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

F = Path(__file__).parent
SNAPSHOT = "4dceeea9541e674633d5a7419694160651a6a6b7"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == SNAPSHOT
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
state = json.loads((F / "b203-panel-state.json").read_bytes())
common = Path(state["packet"])
mechanical = F / ("b203-mechanical-" + SNAPSHOT[:12])


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def git_blob(name):
    return subprocess.check_output(["git", "show", SNAPSHOT + ":" + name])


def check_file(path, row):
    raw = path.read_bytes()
    assert len(raw) == row["bytes"] and len(raw) <= 17000, path
    assert sha(raw) == row["sha256"], path
    assert len(raw.decode("utf-8").splitlines()) == row["lines"], path


inventories = {}
for folder in (common, mechanical):
    raw = (folder / "inventory.json").read_bytes()
    inventory = json.loads(raw)
    assert set(inventory) == {p.name for p in folder.iterdir() if p.name != "inventory.json"}
    for name, row in inventory.items():
        check_file(folder / name, row)
    inventories[folder.name] = {"files": len(inventory), "inventorySha256": sha(raw)}


def joined(folder, prefix):
    paths = sorted(folder.glob(prefix + "-[0-9][0-9].txt"))
    assert paths, prefix
    return "".join(path.read_text("utf-8") for path in paths)


def sections(value):
    matches = list(re.finditer(r"(?m)^FILE ([^\n]+)\n", value))
    result = {}
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(value)
        name = match.group(1)
        assert name not in result, name
        result[name] = value[match.end():end].rstrip() + "\n"
    return result


def check_articles(actual, expected):
    assert set(actual) == set(expected), set(actual) ^ set(expected)
    for name, value in actual.items():
        reference = git_blob(name).decode("utf-8").replace("\r\n", "\n").rstrip() + "\n"
        assert value == reference, name


counts = {}
for prefix, names in (
    ("common", state["commonNewArticles"]),
    ("reused", state["commonReusedArticles"]),
    ("comparison", state["comparisonArticles"]),
):
    actual = sections(joined(common, prefix))
    check_articles(actual, names)
    counts[prefix] = len(actual)
assert counts == {"common": 9, "reused": 5, "comparison": 83}

original = {}
for name in ("batch-203-jmdict.xml", "batch-203-context-jmdict.xml"):
    for entry in ET.fromstring(git_blob("docs/n1-sources/" + name)):
        eid = entry.findtext("ent_seq")
        serialized = ET.canonicalize(ET.tostring(entry, encoding="unicode"), strip_text=True)
        assert eid not in original or original[eid] == serialized
        original[eid] = serialized
complete = ET.fromstring("<JMdict>" + joined(common, "primary") + joined(common, "families") + "</JMdict>")
reconstructed = {}
for entry in complete:
    eid = entry.findtext("ent_seq")
    assert eid not in reconstructed, eid
    reconstructed[eid] = ET.canonicalize(ET.tostring(entry, encoding="unicode"), strip_text=True)
assert reconstructed == original and len(original) == 86
for name, row in json.loads((F / "b203-labels-author-final" / "inventory.json").read_bytes()).items():
    assert sha((mechanical / name).read_bytes()) == row["sha256"], name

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

record = {
    "snapshot": SNAPSHOT, "contentVersion": "31b7c75578fc1f07",
    "packets": inventories, "completeArticleCounts": counts, "completeDictionaryFamilies": 86,
    "identicalRawLabelShards": 22, "negativeControlsRejected": rejected,
    "articleComparison": "Complete Git text with LF normalization and terminal-whitespace normalization only; separate packet article bindings retain exact raw Git and canonical manifest hashes.",
    "buildAttempt": "An unpublished partial mechanical build used a relative tile path as a cwd path and stopped. The partial folder remains at b203-mechanical-incomplete-relative-tile-4dceeea9541e. Corrected construction binds both tile paths under the declared right-edge capture folder; no learner bytes changed and no reviewer received the partial packet.",
    "limits": "Content and evidence delivery/integrity checks, not independent linguistic review or native/phone acceptance.",
}
(F / "b203-review-packet-verification.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(record, ensure_ascii=False, indent=2))
