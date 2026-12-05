"""Preserve an unaccepted local candidate and its demonstrated regression."""
from pathlib import Path, PurePosixPath
import hashlib
import json
import subprocess

F = Path(__file__).parent
ROOT = Path.cwd()
SNAP = "997ddde7f05d2de8765e5b4a00e6e5f1abfb4ce2"
OUT = ROOT / "docs" / "n1-reviews" / "issue-073-blocked"
sha = lambda b: hashlib.sha256(b).hexdigest()
load = lambda p: json.loads(p.read_bytes())
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == SNAP
ledger = load(ROOT / "docs" / "n1-sources" / "issue-073-spelling-cues.json")
assert ledger["status"] == "publication blocked; cross-direction regression confirmed"
assert not ledger["runtimePublished"] and ledger["closure"] is None
assert not OUT.exists()
captured = {}


def put(relative, raw):
    p = PurePosixPath(relative)
    assert not p.is_absolute() and ".." not in p.parts
    target = OUT.joinpath(*p.parts)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
    assert target.read_bytes() == raw
    captured[relative] = {"sha256": sha(raw), "bytes": len(raw)}


def copy_tree(source, target):
    assert source.is_dir(), source
    for path in sorted(source.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts:
            put(target + "/" + path.relative_to(source).as_posix(), path.read_bytes())


packet = F / ("issue73-review-" + SNAP[:12])
for name, meta in load(packet / "inventory.json").items():
    assert sha((packet / name).read_bytes()) == meta["sha256"]
audit_path, = (F / "issue73-review-runs").glob("*receipt.json")
audit = load(audit_path)
assert audit["observedResponseModels"] == {"claude-opus-5.5": 39}
assert audit["maxCallsPerResponse"] == 1 and not audit["overlappingCalls"] and not audit["commonMissing"]
assert len(audit["reports"]) == 1
assert sha((F / "issue73-review-runs" / "all-facets-report-1.md").read_bytes()) == audit["reports"][0]["sha256"]
for source, target in (
    (packet, "packet"),
    (F / ("issue73-render-" + SNAP[:12]), "render"),
    (F / ("issue73-preview-" + SNAP[:12]), "preview"),
    (F / ("issue73-gates-" + SNAP[:12]), "gates"),
    (F / "issue73-review-runs", "reviews"),
    (F / ("issue73-native-source-" + SNAP[:12]), "type-native-source"),
    (F / "issue73-entojp-source-997ddde7", "entojp-native-source"),
):
    copy_tree(source, target)
put("reconciliation.json", (F / "issue73-reconciliation-pending.json").read_bytes())
put("author/document-scorecard.json", (F / "issue73-document-scorecard.json").read_bytes())
for name in (
    "issue73_require_cues.py", "issue73_integrity.py", "issue73_sources.py",
    "issue73_render.py", "b191_preview.py", "b191_capture_preview.py",
    "issue73_gates.py", "issue72_gates.py", "issue73_packet.py",
    "issue73_review_receipt.py", "b193_review_receipt.py", "issue73_checkpoint.py",
):
    put("author/code/" + name, (F / name).read_bytes())
for folder in ("type-native-source", "entojp-native-source"):
    provenance = load(OUT / folder / "provenance.json")
    for path, digest in provenance["sha256"].items():
        assert sha((OUT / folder / path).read_bytes()) == digest, path
gates = load(OUT / "gates" / "results.json")
assert len(gates["gates"]) == 7 and all(g["exitCode"] == 0 for g in gates["gates"])
for g in gates["gates"]:
    assert sha((OUT / "gates" / (g["name"] + ".txt")).read_bytes()) == g["outputSha256"]
record = {
    "snapshot": SNAP,
    "status": "blocked; not approved or published",
    "reviewIdentity": ledger["reviewIdentity"],
    "actualResponseModels": audit["observedResponseModels"],
    "reviewAudit": "reviews/" + audit_path.name,
    "reports": [{"report": "reviews/all-facets-report-1.md", "sha256": audit["reports"][0]["sha256"]}],
    "reconciliation": "reconciliation.json",
    "reconciliationSha256": captured["reconciliation.json"]["sha256"],
    "packetInventory": "packet/inventory.json",
    "auditPathAliases": {"sources": "packet", "render": "render"},
    "typeNativeSource": "type-native-source/provenance.json",
    "enToJpNativeSource": "entojp-native-source/provenance.json",
    "notes": [
        "Local recovery checkpoint only. Neither passing Type checks nor the author's earlier documentation score closes the confirmed EnToJp regression.",
        "Original reviewer report and all original evidence are byte-preserved; the later native witness does not alter the frozen initial packet.",
        "The original review's approximate percentages are not measured exposure or learner rates and are not adopted.",
        "The original report miscounts text files: the audit proves 15 inventoried payloads plus the inventory itself, or 16 text files.",
        "Both native executions use the actual committed word trees; the control variants in the packet are separate hypothetical inputs.",
        "The native source archives preserve raw Android sources and Apache-2.0 license. The bounded EnToJp replay embeds the complete prior capture as a hash-verified input.",
        "Author helpers preserve local execution layout, not a standalone CLI; native provenance gives replay commands. Private events and prompts are not published.",
        "Unit fixture logs include deliberate 429 retries and a duplicate ZIP-name warning; all 488 tests passed. Those gates do not cover the demonstrated prompt leak.",
        "No Compose, physical device, native-speaker, full sync/SRS or future-corpus acceptance is claimed.",
        "Owner authorization for an Android prerequisite or the multiple-choice trade-off was not obtained; #73 and B197 remain unpublished."
    ]
}
put("provenance.json", (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode())
inventory = {"snapshot": SNAP, "status": record["status"], "files": dict(sorted(captured.items()))}
raw = (json.dumps(inventory, ensure_ascii=False, indent=2) + "\n").encode()
(OUT / "capture-inventory.json").write_bytes(raw)
assert {p.relative_to(OUT).as_posix() for p in OUT.rglob("*") if p.is_file()} == set(captured) | {"capture-inventory.json"}
print(json.dumps({"capturedFiles": len(captured), "bytes": sum(r["bytes"] for r in captured.values()),
                  "inventorySha256": sha(raw), "status": record["status"]}))
