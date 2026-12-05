"""Verify the exact common snapshot and both blind packet inventories."""
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", *args])


snapshot = git("rev-parse", "HEAD").decode().strip()
assert snapshot == "39c357fdff8467546d66eb18c2460b8c25e2408a"
assert not git("status", "--porcelain").strip()
capture = json.loads((F / "b201-author-draft-author-checked.json").read_bytes())
previous = json.loads((F / "b201-author-draft-labels.json").read_bytes())
for name, digest in capture["files"].items():
    assert sha(git("show", snapshot + ":" + name)) == digest, name
    if not name.startswith("docs/"):
        assert previous["files"][name] == digest, name
assert capture["selectorHeadersDigest"] == previous["selectorHeadersDigest"]
state = json.loads((F / "b201-panel-state.json").read_bytes())
assert state["snapshot"] == snapshot
packets = {}
for prefix in ("packet", "mechanical"):
    folder = F / f"b201-{prefix}-{snapshot[:12]}"
    inventory_bytes = (folder / "inventory.json").read_bytes()
    inventory = json.loads(inventory_bytes)
    assert {p.name for p in folder.iterdir()} == set(inventory) | {"inventory.json"}
    for name, row in inventory.items():
        raw = (folder / name).read_bytes()
        assert sha(raw) == row["sha256"] and len(raw) == row["bytes"], name
        assert len(raw.decode("utf-8").splitlines()) == row["lines"], name
        assert len(raw) <= 17000, name
    packets[prefix] = {
        "directory": str(folder), "payloadCount": len(inventory),
        "inventorySha256": sha(inventory_bytes),
        "payloadBytes": sum(row["bytes"] for row in inventory.values()),
    }

common = F / f"b201-packet-{snapshot[:12]}"
hidden = {
    "authorCorrections", "provisionalDecisions", "reuseDecisions", "readingSafetyEvidence",
    "meaningChoiceEvidence", "postDraftInspection", "nameIllustrationEvidence",
    "supportSelection", "labelFollowup", "additionalLabelFollowup", "scopeNotes", "curationCorrection",
}


def check_neutral(value):
    if isinstance(value, dict):
        assert not hidden.intersection(value), hidden.intersection(value)
        for item in value.values():
            check_neutral(item)
    elif isinstance(value, list):
        for item in value:
            check_neutral(item)


for prefix in ("external", "source-record", "quiz-wordQuizAudit", "quiz-kanjiQuizAudit"):
    raw = "".join(p.read_text("utf-8") for p in sorted(common.glob(prefix + "-*.txt")))
    check_neutral(json.loads(raw))
family_ids = []
for prefix in ("primary", "families"):
    raw = "".join(p.read_text("utf-8") for p in sorted(common.glob(prefix + "-*.txt")))
    family_ids.extend(e.findtext("ent_seq") for e in ET.fromstring("<root>" + raw + "</root>"))
original = ET.fromstring(git("show", snapshot + ":docs/n1-sources/batch-201-jmdict.xml"))
assert len(family_ids) == len(set(family_ids)) == len(original) == 71
assert set(family_ids) == {e.findtext("ent_seq") for e in original}
bound = json.loads("".join(p.read_text("utf-8") for p in sorted(common.glob("article-bindings-*.txt"))))
assert set(bound["articles"]) == set(state["commonNewArticles"] + state["commonReusedArticles"])
for name, row in bound["articles"].items():
    raw = git("show", snapshot + ":" + name)
    assert sha(raw) == row["rawGitBlobSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == row["canonicalManifestSha256"]

evidence_names = [
    "b201-candidate-commit.json", "b201-author-draft-author-checked.json",
    "b201-pre-freeze-validate.log", "b201-pre-freeze-manifest.log",
    f"b201-manifest-{snapshot[:12]}.json", f"b201-package-check-{snapshot[:12]}.txt",
    "b201-document-rounds.json", "b201-meaning-regressions.json",
    "b201-meaning-followup-labels.json", "b201-final-author-delta.json",
    "b201-native-source-binding.json", "b201-native-guards/green-labels/report.json",
    "b201-native-guards/red-incremental-labels/report.json", "b201-render-dossier-labels/inventory.json",
]
record = {
    "snapshot": snapshot, "baseCommit": capture["baseCommit"],
    "contentVersion": capture["contentVersion"], "rawChangedPathsVerified": len(capture["files"]),
    "commonNewArticles": len(state["commonNewArticles"]),
    "commonReusedArticles": len(state["commonReusedArticles"]),
    "comparisonArticlesSupplied": len(state["comparisonArticles"]),
    "completeFamiliesSupplied": len(family_ids), "packets": packets,
    "evidenceSha256": {name: sha((F / name).read_bytes()) for name in evidence_names},
    "runtimeUnchangedAfterFinalProofs": True,
    "rulings": [
        "Three serial blind facets from independently verified model families, followed by bounded reconciliation; do not reuse older batches' reviewers as a worker pool.",
        "Preserve complete reports, actual tool extents, unsuccessful invocations and original evidence; no silent relabeling of captures or native runs.",
        "No denied-access workaround. Prefer the visible App child and its normal permission flow.",
    ],
    "limits": [
        "Local review boundary, not independent review, public CI, publication or downloaded delivery.",
        "The 113 supplied comparison articles are distinct from the author's 122 complete baseline-card inspections; report actual reviewer extents.",
        "Raw lint 13 errors/33 warnings, seven latent reading cases and six inherited-CRLF whitespace diagnostics retain their bounded evidence and dispositions.",
        "No native-speaker, installed Android, handset, font, touch or accessibility acceptance.",
        "Author rubric scores were explicitly recorded retrospectively, not as contemporaneous decisions.",
    ],
}
out = F / "b201-review-freeze.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({
    "snapshot": snapshot, "rawPaths": len(capture["files"]), "families": len(family_ids),
    "articleBindings": len(bound["articles"]), "comparisons": len(state["comparisonArticles"]),
    "packetPayloads": {name: row["payloadCount"] for name, row in packets.items()},
    "freezeSha256": sha(out.read_bytes()),
}))
