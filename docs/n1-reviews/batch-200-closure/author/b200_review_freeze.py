"""Verify the frozen B200 sample and retain the exact review boundary."""
from pathlib import Path
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET

F = Path(__file__).parent


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", *args])


snapshot = git("rev-parse", "HEAD").decode().strip()
assert snapshot == "98790369cb1f6a32d6b6d3f6b303dcd237744721"
assert not git("status", "--porcelain").strip()
capture = json.loads((F / "b200-author-draft-author-checked.json").read_bytes())
for name, digest in capture["files"].items():
    assert sha(git("show", snapshot + ":" + name)) == digest, name
state = json.loads((F / "b200-panel-state.json").read_bytes())
assert state["snapshot"] == snapshot
packets = {}
for prefix in ("packet", "mechanical"):
    folder = F / f"b200-{prefix}-{snapshot[:12]}"
    inventory_bytes = (folder / "inventory.json").read_bytes()
    inventory = json.loads(inventory_bytes)
    assert {p.name for p in folder.iterdir()} == set(inventory) | {"inventory.json"}
    for name, row in inventory.items():
        raw = (folder / name).read_bytes()
        assert sha(raw) == row["sha256"], name
        assert len(raw) == row["bytes"], name
        assert len(raw.decode("utf-8").splitlines()) == row["lines"], name
        assert len(raw) <= 17000, name
    packets[prefix] = {
        "directory": str(folder), "payloadCount": len(inventory),
        "inventorySha256": sha(inventory_bytes),
        "payloadBytes": sum(row["bytes"] for row in inventory.values())
    }

common = F / f"b200-packet-{snapshot[:12]}"
hidden = {
    "authorCorrections", "provisionalDecisions", "reuseDecisions",
    "readingSafetyEvidence", "meaningChoiceEvidence", "postDraftInspection",
    "nameIllustrationEvidence", "supportSelection", "labelFollowup",
    "additionalLabelFollowup", "scopeNotes"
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
original = ET.fromstring(git("show", snapshot + ":docs/n1-sources/batch-200-jmdict.xml"))
assert len(family_ids) == len(set(family_ids)) == len(original) == 165
assert set(family_ids) == {e.findtext("ent_seq") for e in original}
bound = json.loads("".join(p.read_text("utf-8") for p in sorted(common.glob("article-bindings-*.txt"))))
assert set(bound["articles"]) == set(state["commonNewArticles"] + state["commonReusedArticles"])
for name, row in bound["articles"].items():
    raw = git("show", snapshot + ":" + name)
    assert sha(raw) == row["rawGitBlobSha256"]
    assert sha(raw.replace(b"\r\n", b"\n")) == row["canonicalManifestSha256"]

evidence_names = [
    "b200-candidate-commit.json", "b200-author-draft-author-checked.json",
    "b200-author-draft-integrity.json", "b200-author-integrity-diagnostic.json",
    "b200-pre-freeze-whitespace.json", "b200-pre-freeze-validate.log",
    "b200-pre-freeze-manifest.log", f"b200-manifest-{snapshot[:12]}.json",
    f"b200-package-check-{snapshot[:12]}.txt", "b200-document-rounds.json",
    "b200-meaning-regressions.json", "b200-final-new-target-delta.json",
    "b200-native-source-binding.json", "b200-native-guards/green-all-32/report.json",
    "b200-render-dossier/inventory.json",
]
record = {
    "snapshot": snapshot, "baseCommit": capture["baseCommit"],
    "contentVersion": capture["contentVersion"], "rawChangedPathsVerified": len(capture["files"]),
    "commonNewArticles": len(state["commonNewArticles"]),
    "commonReusedArticles": len(state["commonReusedArticles"]),
    "comparisonArticlesSupplied": len(state["comparisonArticles"]),
    "completeFamiliesSupplied": len(family_ids), "packets": packets,
    "evidenceSha256": {name: sha((F / name).read_bytes()) for name in evidence_names},
    "scorecardTimingAddendum": "The original b200-document-rounds.json preceded completion of the full word-meaning proof. That proof completed at unchanged contentVersion 0b9ae15a0c09faaf; its preserved hash is bound here. The original timing/remainingGates field is not rewritten.",
    "rulings": [
        "The established N1 contract requires three distinct-family serial blind facets and scoped confirmations, superseding generic one-review/no-re-review execution-skill defaults.",
        "Retain original evidence, reports and intermediate failures for the durable N1 closure; do not delete the plan evidence as a generic execution-skill cleanup.",
        "Preserve raw inherited CRLF in 手. Git's cr-at-eol option recognizes those line terminators while retaining its normal whitespace checks; the default check's three diagnostics and exact cause remain recorded."
    ],
    "limits": [
        "This is a local review boundary, not independent review, publication, CI or downloaded-package acceptance.",
        "Inventory hashes establish byte consistency, not reviewer comprehension or native linguistic approval.",
        "The 241 supplied comparison cards are not the author's 228-card manual-inspection count; report actual review extents.",
        "Raw legacy lint remains 22 errors/30 warnings with its existing diagnostics and scoped dispositions.",
        "No B200 Android handset, native font, touch, accessibility or import-transaction evidence is asserted."
    ]
}
with (F / "b200-review-freeze.json").open("x", encoding="utf-8", newline="\n") as stream:
    stream.write(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({
    "snapshot": snapshot, "rawPaths": len(capture["files"]),
    "families": len(family_ids), "articleBindings": len(bound["articles"]),
    "packetPayloads": {name: row["payloadCount"] for name, row in packets.items()},
    "freezeSha256": sha((F / "b200-review-freeze.json").read_bytes())
}, ensure_ascii=False))
