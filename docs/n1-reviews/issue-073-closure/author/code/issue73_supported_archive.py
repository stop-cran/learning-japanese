"""Verify and preserve the accepted repair, including its rejected predecessor."""
from collections import Counter
from pathlib import Path, PurePosixPath
import hashlib
import json
import re
import subprocess

F = Path(__file__).parent
C = F.parent.parent / "08539ac5-45ce-40ef-908f-2cd9a0b6eda3" / "files"
ROOT = Path.cwd()
SNAP = "1a6dd734e8ab53a38d227ee36e80af6098bbb155"
BASE = "73eb93f96a7ff7ba9066bd473f1abccc828e457e"
APP = "c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07"
REJECTED = "da21b4dfabb486942d13274d9100dd264ec9eef8"
CLOSURE = "docs/n1-reviews/issue-073-closure"
OUT = ROOT / CLOSURE
LEDGER = ROOT / "docs" / "n1-sources" / "issue-073-spelling-cues.json"
sha = lambda b: hashlib.sha256(b).hexdigest()
load = lambda p: json.loads(p.read_bytes())
git = lambda *a: subprocess.check_output(["git", "-c", "core.longpaths=true", *a], cwd=ROOT)
assert git("rev-parse", "HEAD").decode().strip() == SNAP
assert not OUT.exists() and not LEDGER.exists()
assert b"docs/n1-reviews/issue-073-closure/** -text" in (ROOT / ".gitattributes").read_bytes()
for old in (REJECTED, "997ddde7f05d2de8765e5b4a00e6e5f1abfb4ce2"):
    assert subprocess.run(["git", "merge-base", "--is-ancestor", old, SNAP], cwd=ROOT).returncode == 1
for tree in ("kanji", "strokes", "articles", "docs/n1-sources"):
    assert git("rev-parse", SNAP + ":" + tree) == git("rev-parse", BASE + ":" + tree), tree

payloads = {}


def put(relative, raw):
    p = PurePosixPath(relative)
    assert not p.is_absolute() and ".." not in p.parts
    assert p.name not in {"events.jsonl", "session.json", "state.db"}
    assert relative not in payloads
    assert not re.search(rb"(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})", raw), relative
    payloads[relative] = raw


def copy_tree(source, target):
    assert source.is_dir(), source
    for path in sorted(source.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts:
            put(target + "/" + path.relative_to(source).as_posix(), path.read_bytes())


packet = F / ("issue73-supported-review-" + SNAP[:12])
packet_raw = (packet / "inventory.json").read_bytes()
assert sha(packet_raw) == "f795f9c5c740b8520d04bc89db7745f6c3b26e0048013865d4c3dda0534d40eb"
for name, meta in json.loads(packet_raw)["files"].items():
    assert sha((packet / name).read_bytes()) == meta["sha256"], name
reviews = F / "issue73-supported-review-runs"
audit_path, = reviews.glob("*receipt.json")
audit = load(audit_path)
assert audit["snapshot"] == SNAP and audit["sessionId"] == "c8ba59c1-911c-431a-a6c5-ee037cf1e5aa"
assert audit["observedResponseModels"] == {"gpt-6-astra": 69}
assert audit["maxCallsPerResponse"] == 1 and not audit["overlappingCalls"] and not audit["commonMissing"]
assert all(r["success"] for r in audit["timings"]) and len(audit["reports"]) == 1
assert len([r for r in audit["views"] if r.get("image")]) == 7
assert sha((reviews / "all-facets-report-1.md").read_bytes()) == audit["reports"][0]["sha256"]
for probe in load(reviews / "probes.json"):
    for key in ("command", "output"):
        assert sha((reviews / probe[key]).read_bytes()) == probe[key + "Sha256"]
reconciliation = load(F / "issue73-supported-reconciliation.json")
assert reconciliation["snapshot"] == SNAP and not reconciliation["findings"]
assert reconciliation["review"]["reportSha256"] == audit["reports"][0]["sha256"]

integrity_dir = F / ("issue73-supported-integrity-" + SNAP[:12])
integrity = load(integrity_dir / "integrity.json")
assert integrity["candidate"] == SNAP and integrity["base"] == BASE and integrity["appCommit"] == APP
native_source = integrity_dir / "native-source"
native_provenance = load(native_source / "provenance.json")
for path, digest in native_provenance["sha256"].items():
    assert sha((native_source / path).read_bytes()) == digest, path
native = load(F / "issue73-supported-native-1a6dd734.json")
assert native["inputs"]["before"]["commit"] == BASE and native["inputs"]["after"]["commit"] == SNAP
assert native["androidRevision"] == APP and native["wordArticles"] == 5762
assert native["stages"]["before"]["correctHints"] == 0 and native["stages"]["after"]["correctHints"] == 4
assert native["stages"]["before"]["grades"] == native["stages"]["after"]["grades"]
assert native["stages"]["before"]["commonPrompts"] == native["stages"]["after"]["commonPrompts"]
assert native["stages"]["before"]["directedScoresChecked"] == native["stages"]["after"]["directedScoresChecked"] == 23042
assert native["stages"]["before"]["optionDigest144"] == native["stages"]["after"]["optionDigest144"]
native_zip = (F / "issue73-supported-native-1a6dd734.zip").read_bytes()
assert sha(native_zip) == integrity["nativeArchiveSha256"]
gates_dir = F / ("issue73-gates-" + SNAP[:12])
gates = load(gates_dir / "results.json")
assert len(gates["gates"]) == 7 and all(g["exitCode"] == 0 for g in gates["gates"])
for g in gates["gates"]:
    assert sha((gates_dir / (g["name"] + ".txt")).read_bytes()) == g["outputSha256"], g["name"]
red = (F / "issue73-validator-red.txt").read_bytes()
assert b"FAILED (failures=46)" in red and b"Ran 4 tests" in red

for source, target in (
    (packet, "packet"), (reviews, "reviews"), (integrity_dir, "integrity"),
    (F / "issue73-supported-native-c253e650", "native-retrieval"),
    (gates_dir, "gates"), (F / ("issue73-supported-readability-" + SNAP[:12]), "readability"),
):
    copy_tree(source, target)
for scope in ("words", "contract", "word-contract"):
    for kind in ("preview", "render"):
        copy_tree(F / ("issue73-supported-" + scope + "-" + kind + "-" + SNAP[:12]),
                  kind + "/" + scope)
copy_tree(F / ("issue73-supported-word-contract-render-" + SNAP[:12] + "-failed-anchor"),
          "preview-recovery/failed-anchor")
put("native-source.zip", native_zip)
put("native-report.json", (F / "issue73-supported-native-1a6dd734.json").read_bytes())
put("reconciliation.json", (F / "issue73-supported-reconciliation.json").read_bytes())
put("author/document-scorecard.json", (F / "issue73-supported-scorecard.json").read_bytes())
put("author/validator-red.txt", red)

old_root = "docs/n1-reviews/issue-073-blocked/"
old_inventory_raw = git("show", REJECTED + ":" + old_root + "capture-inventory.json")
old_inventory = json.loads(old_inventory_raw)
assert len(old_inventory["files"]) == 83
for path, meta in old_inventory["files"].items():
    raw = git("show", REJECTED + ":" + old_root + path)
    assert sha(raw) == meta["sha256"], path
    put("history/rejected/" + path, raw)
put("history/rejected/capture-inventory.json", old_inventory_raw)

for name, digest in (
    ("issue73-compose-coordinator-verification.json",
     "d7222b014e23079100c6b05eb7d2ebfb9c2cae6b947d4961de7779e5c867ca06"),
    ("issue73-core-replay-1a6dd734/coordinator-execution-verification.json",
     "2b8628823a42b514cb337489bf4f6f41372d0d99ec6f8128e7df31758f276998"),
    ("issue73-candidate-1a6dd734-publication-gates.json",
     "0462687ba53a100ea9791927ff083724020441eff853e0cc2ec3e83087ca72f4"),
):
    raw = (C / name).read_bytes()
    assert sha(raw) == digest, name
    put("coordinator/" + PurePosixPath(name).name, raw)
coordinator_gates = load(C / "issue73-candidate-1a6dd734-publication-gates.json")
assert coordinator_gates["candidate"] == SNAP
for g in coordinator_gates["runs"]:
    raw = (C / g["log"]).read_bytes()
    assert g["exitCode"] == 0 and sha(raw) == g["sha256"]
    put("coordinator/" + g["log"], raw)
for name in (
    "issue73_supported_archive.py", "issue73_supported_publication.py",
    "issue73_supported_record_publication.py", "issue73_supported_review_receipt.py",
    "b193_review_receipt.py", "b196-publication-effective.py", "b188_ci_run.py",
    "issue73_supported_integrity.py", "issue73_supported_packet.py",
    "issue73_supported_render.py", "issue73_supported_readability.py",
    "issue73_supported_gates.py", "issue72_gates.py", "issue73_supported_replay.py",
):
    put("author/code/" + name, (F / name).read_bytes())

index_raw = git("show", SNAP + ":docs/n1-sources/source-index.json")
pending = [r for r in json.loads(index_raw) if r["statusAtFreeze"] == "pending"]
paths = set(git("ls-tree", "-r", "--name-only", "-z", SNAP, "--", "kanji").decode().strip("\0").split("\0"))
remaining = [r for r in pending if r["article"] not in paths]
grades = Counter(r["metadata"]["grade"] for r in remaining)
assert len(pending) == 1228 and len(remaining) == 210 and grades["8"] == 15
assert sum(v for k, v in grades.items() if k in {"9", "10"}) == 195
accounting = dict(pendingAtFreeze=1228, delivered=1018, remaining=210,
                  remainingJoyo=15, remainingNameUse=195, newKanji=0, newWords=0,
                  sourceIndexSha256=sha(index_raw),
                  note="Membership re-counted from committed paths; unchanged kanji/source-index trees preserve accepted B199 level and baseline accounting.")
put("accounting.json", (json.dumps(accounting, indent=2) + "\n").encode())
record = {
    "snapshot": SNAP, "base": BASE, "appCommit": APP,
    "reviewIdentity": "issue73-supported-" + SNAP[:12],
    "actualResponseModels": audit["observedResponseModels"],
    "reviewAudit": "reviews/" + audit_path.name,
    "reports": [{"report": "reviews/all-facets-report-1.md", "sha256": audit["reports"][0]["sha256"]}],
    "reconciliation": "reconciliation.json", "reconciliationSha256": sha(payloads["reconciliation.json"]),
    "packetInventory": "packet/inventory.json",
    "auditPathAliases": {"sources": "packet", "supplement": "integrity"},
    "executableSource": "integrity/native-source/provenance.json",
    "nativeArchive": "native-source.zip", "nativeArchiveSha256": sha(native_zip),
    "historicalCheckpoint": REJECTED,
    "historicalInventory": "history/rejected/capture-inventory.json",
    "historicalInventorySha256": sha(old_inventory_raw),
    "notes": [
        "Original reports, packet, screenshots, execution artifacts and rejected checkpoint are byte-preserved. Private events and prompts are not published.",
        "Event metadata establishes observed response models, serial calls and matched delivery, not comprehension. Full-source and partial-source boundaries remain in the original report.",
        "The original rejected snapshot is historical evidence only. Its unresolved record is superseded by this reconciliation, not silently rewritten.",
        "Both native inputs are the complete committed 5,762-word trees. Current runtime remains byte-identical to the reviewed candidate.",
        "The full-tree JVM replay has documented stand-ins; the separate actual-article Compose/Room tests exercise the real parser/entity/database/ViewModel/Screen path.",
        "Neither source review, browser screenshots nor Robolectric certifies handset/APK, native-speaker or all historical-client behavior.",
        "Author/code preserves helpers and local execution layout. The frozen executed native source is separately captured under integrity/native-source.",
        "The integrity helper's unused import was removed after its recorded execution; no execution is claimed for later publication/archive helpers merely because their source is retained.",
        "Fixture retry and duplicate-ZIP-name warnings are not live service failures. All seven candidate gates exited zero.",
        "Checkout budgets include local line endings; commit-bound publication ZIP and anonymous indexed-asset verification remain separate gates.",
        "Evidence hashes prove byte consistency, not linguistic correctness or an immutable GitHub release policy."
    ]
}
put("provenance.json", (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode())
inventory = {"snapshot": SNAP, "files": {
    p: {"sha256": sha(raw), "bytes": len(raw)} for p, raw in sorted(payloads.items())
}}
inventory_raw = (json.dumps(inventory, ensure_ascii=False, indent=2) + "\n").encode()
ledger = {
    "schemaVersion": 1, "issue": 73, "kind": "supported typing-only spelling-cue repair",
    "baseCommit": BASE, "reviewedSnapshot": SNAP, "appCommit": APP,
    "status": "review closed; publication pending", "runtimePublished": False,
    "contentVersion": integrity["contentVersion"], "manifestSha256": integrity["manifestSha256"],
    "runtimeManifestEntries": integrity["runtimeManifestEntries"],
    "reviewIdentity": record["reviewIdentity"], "accounting": accounting,
    "changedRuntimeFiles": integrity["changedRuntimeFiles"],
    "articleScope": integrity["headerChecks"],
    "evidence": {
        "review": {"status": "accepted", "actualResponseModels": audit["observedResponseModels"],
                   "report": CLOSURE + "/reviews/all-facets-report-1.md",
                   "audit": CLOSURE + "/" + record["reviewAudit"]},
        "reconciliation": CLOSURE + "/reconciliation.json",
        "source": CLOSURE + "/packet/source-record.json",
        "native": CLOSURE + "/native-report.json",
        "compose": CLOSURE + "/coordinator/issue73-compose-coordinator-verification.json",
        "gates": CLOSURE + "/gates/results.json",
        "historicalRejection": CLOSURE + "/history/rejected/provenance.json"
    },
    "closure": {"path": CLOSURE, "captureInventorySha256": sha(inventory_raw),
                "capturedFiles": len(payloads)},
    "publication": None
}
for relative, raw in payloads.items():
    target = OUT / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
    assert target.read_bytes() == raw
(OUT / "capture-inventory.json").write_bytes(inventory_raw)
LEDGER.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
assert {p.relative_to(OUT).as_posix() for p in OUT.rglob("*") if p.is_file()} == set(payloads) | {"capture-inventory.json"}
print(json.dumps({"capturedFiles": len(payloads), "bytes": sum(map(len, payloads.values())),
                  "inventorySha256": sha(inventory_raw), "accounting": accounting,
                  "actualResponseModels": audit["observedResponseModels"]}))
