"""Capture immutable maintenance evidence; never alter the frozen reviewer packet."""
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import subprocess
import zipfile

F = Path(__file__).parent
C = F.parent.parent / "08539ac5-45ce-40ef-908f-2cd9a0b6eda3" / "files"
ROOT = Path.cwd()
OUT = ROOT / "docs" / "n1-reviews" / "issue-072-closure"
SNAP = "3beafeb0a4cec1329794c5465416943a75e44b9a"
sha = lambda data: hashlib.sha256(data).hexdigest()
load = lambda path: json.loads(path.read_bytes())
git = lambda *a: subprocess.check_output(["git", "-c", "core.longpaths=true", *a])
assert git("rev-parse", "HEAD").decode().strip() == SNAP
ledger = load(ROOT / "docs" / "n1-sources" / "issue-072-reading-choice-repair.json")
assert ledger["reviewedSnapshot"] == SNAP and not ledger["runtimePublished"]
captured = {}


def put(relative, raw):
    p = PurePosixPath(relative)
    assert not p.is_absolute() and ".." not in p.parts
    target = OUT.joinpath(*p.parts)
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        assert target.read_bytes() == raw, relative
    else:
        target.write_bytes(raw)
    assert target.read_bytes() == raw
    captured[relative] = {"sha256": sha(raw), "bytes": len(raw)}


def copy_tree(source, target):
    assert source.is_dir(), source
    for path in sorted(source.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts:
            put(target + "/" + path.relative_to(source).as_posix(), path.read_bytes())


packet = F / ("issue72-review-" + SNAP[:12])
for name, meta in load(packet / "inventory.json").items():
    assert sha((packet / name).read_bytes()) == meta["sha256"], name
copy_tree(packet, "packet")
copy_tree(F / ("issue72-render-" + SNAP[:12]), "render")
copy_tree(F / ("issue72-preview-" + SNAP[:12]), "preview")
copy_tree(F / ("issue72-gates-" + SNAP[:12]), "gates")
copy_tree(F / "issue72-review-runs", "reviews")
audit_path = next((F / "issue72-review-runs").glob("*receipt.json"))
audit = load(audit_path)
assert audit["observedResponseModels"] == {"claude-opus-5.5": 46}
assert audit["maxCallsPerResponse"] == 1 and not audit["overlappingCalls"]
assert not audit["commonMissing"] and len(audit["reports"]) == 2
assert all(row["success"] for row in audit["timings"])
for i, row in enumerate(audit["reports"], 1):
    text = (F / "issue72-review-runs" / f"all-facets-report-{i}.md").read_bytes()
    assert sha(text) == row["sha256"], i
gates = load(F / ("issue72-gates-" + SNAP[:12]) / "results.json")
assert len(gates["gates"]) == 7 and all(g["exitCode"] == 0 for g in gates["gates"])
for g in gates["gates"]:
    assert sha((F / ("issue72-gates-" + SNAP[:12]) / (g["name"] + ".txt")).read_bytes()) == g["outputSha256"]
before = load(F / "issue72-native-55f0e01814ff.json")
assert sum(r["draws"] for r in before["readingResults"]) == 6307
assert sum(r["firstSeed"] is not None for r in before["readingResults"]) == 6
assert sum(r["seeds"] for r in before["meaningResults"]) == 640
assert sum(len(r["quartets"]) for r in before["meaningResults"]) == 309
names = [
    "issue72-native-55f0e01814ff.json",
    "issue72-actual-native-75c1e0341e31.json",
    "issue72-actual-meaning-quartets-75c1e0341e31.tsv",
    "issue72-actual-starter-superset-75c1e0341e31.json",
    "issue72-source-membership-75c1e0341e31.json",
    "issue72-final-input-source-binding-3beafeb0a4ce.json",
    "issue72-parsed-production-inputs-3beafeb0a4ce.json",
    "issue72-integrity-3beafeb0a4ce.json",
    "issue72-integrity-3beafeb0a4ce-v2.json",
    "issue72-document-scorecard.json",
]
for name in names:
    put("author/" + name, (F / name).read_bytes())
for name in ("issue72_native.py", "issue72_integrity.py", "issue72_render.py",
             "issue72_render_final.py", "issue72_packet.py", "issue72_gates.py",
             "issue72_review_receipt.py", "b193_review_receipt.py", "issue72_archive.py"):
    put("author/code/" + name, (F / name).read_bytes())
bundle = (C / "issue72-executable-source-3beafeb0.zip").read_bytes()
assert sha(bundle) == "5dbdf8b7befb08b50e433a6bddba5170e319a1dbdde41660aa3e9eaebe1ff12d"
manifest_raw = (C / "issue72-executable-provenance-3beafeb0.json").read_bytes()
assert sha(manifest_raw) == "828a75a5343078e5553b899483f5c021743781858a68e63d7b7deb24e5065ff9"
manifest = json.loads(manifest_raw)
with zipfile.ZipFile(io.BytesIO(bundle)) as z:
    assert set(z.namelist()) == set(manifest["sourceFiles"]) | {"provenance.json"}
    assert z.read("provenance.json") == manifest_raw
    for name in z.namelist():
        raw = z.read(name)
        if name != "provenance.json":
            meta = manifest["sourceFiles"][name]
            assert sha(raw) == meta["sha256"] and len(raw) == meta["bytes"], name
        put("executable-source/" + name, raw)
for name, meta in manifest["inputFilesNotDuplicated"].items():
    folder, file = name.split("/", 1)
    raw = ((F if folder == "owner" else C) / file).read_bytes()
    assert sha(raw) == meta["sha256"] and len(raw) == meta["bytes"], name
    put("executable-source/" + name, raw)
for name in ("issue72-source-membership-3beafeb0a4ce.json",):
    put("author/" + name, (C / name).read_bytes())
provenance = {
    "snapshot": SNAP,
    "reviewIdentity": "issue72-all-facets-3beafeb0-claude-opus-5.5",
    "actualResponseModels": audit["observedResponseModels"],
    "reviewAudit": "reviews/" + audit_path.name,
    "reports": [
        {"report": "reviews/all-facets-report-" + str(i) + ".md", "sha256": r["sha256"]}
        for i, r in enumerate(audit["reports"], 1)
    ],
    "reconciliation": "reconciliation.json",
    "reconciliationSha256": sha((OUT / "reconciliation.json").read_bytes()),
    "packetInventory": "packet/inventory.json",
    "auditPathAliases": {"sources": "packet", "render": "render"},
    "executableSource": "executable-source/provenance.json",
    "sourceArchiveSha256": sha(bundle),
    "notes": [
        "Original reports, their addendum, packet, captures and evidence are byte-preserved. Raw session events and private prompts are not published.",
        "Native option sweeps and the source model executed at 75c1e034. Final input equality is not re-execution. The final JVM importer executed separately at 3beafeb0.",
        "Author/code contains historical writer-local helpers with local path assumptions; it is not a portable CLI. The executable-source manifest gives the separate coordinator replay setup and dependencies.",
        "The original integrity count label is superseded by v2; both reports are retained.",
        "Unit fixture logs include deliberate 429 retries and a duplicate ZIP-name warning; all 488 tests passed.",
        "Checkout budget figures include local line endings; publication uses immutable GitHub ZIP and package receipts.",
        "Evidence hashes establish byte consistency, not linguistic correctness or review comprehension."
    ]
}
put("provenance.json", (json.dumps(provenance, ensure_ascii=False, indent=2) + "\n").encode())
captured["reconciliation.json"] = {
    "sha256": sha((OUT / "reconciliation.json").read_bytes()),
    "bytes": (OUT / "reconciliation.json").stat().st_size
}
inventory = {"snapshot": SNAP, "files": dict(sorted(captured.items()))}
raw = (json.dumps(inventory, ensure_ascii=False, indent=2) + "\n").encode()
path = OUT / "capture-inventory.json"
assert not path.exists()
path.write_bytes(raw)
assert {p.relative_to(OUT).as_posix() for p in OUT.rglob("*") if p.is_file()} == set(captured) | {"capture-inventory.json"}
print(json.dumps({"capturedFiles": len(captured), "bytes": sum(r["bytes"] for r in captured.values()),
                  "inventorySha256": sha(raw), "actualModel": audit["observedResponseModels"]}))
