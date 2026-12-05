"""Freeze the accepted repair evidence and remove only its named browser outputs."""
import hashlib
import json
import subprocess
from pathlib import Path


FILES = Path(__file__).parent
ROOT = Path.cwd()
MAINTENANCE = FILES / "partner-notes-maintenance-e7c9cc7f"
COORDINATOR = FILES.parent.parent / "08539ac5-45ce-40ef-908f-2cd9a0b6eda3" / "files"
PROPOSAL = COORDINATOR / "partner-note-fix-v2-20a0dc46"
DEST = ROOT / "docs" / "n1-reviews" / "partner-notes-maintenance"
SNAPSHOT = "03538fefe270c6328936dd84bc5e7b77213a0a9f"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        assert path.read_bytes() == data, path
    else:
        with path.open("xb") as stream:
            stream.write(data)


def put_json(path, value):
    put(path, (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode())


def main():
    assert subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip() == SNAPSHOT
    assert not (DEST / "capture-inventory.json").exists(), "Already frozen; inspect rather than overwrite."
    reconciliation = json.loads((MAINTENANCE / "reconciliation.json").read_bytes())
    assert not reconciliation["unresolvedFindings"]
    assert sha((MAINTENANCE / "review-report.txt").read_bytes()) == reconciliation["review"]["reportSha256"]
    assert "0 error" in (MAINTENANCE / "validate-publication.txt").read_text("utf-8").lower()
    subprocess.run(["git", "diff", "--exit-code", "--", "manifest.json"], check=True)
    images = json.loads((MAINTENANCE / "image-bindings.json").read_bytes())["images"]
    extra_browser_files = [
        "console-2026-12-05T15-14-12-929Z.log",
        "page-2026-12-05T15-14-13-176Z.yml", "page-2026-12-05T15-15-05-721Z.yml",
        "page-2026-12-05T15-15-11-378Z.yml", "page-2026-12-05T15-15-16-792Z.yml",
        "page-2026-12-05T15-15-22-253Z.yml", "page-2026-12-05T15-15-28-114Z.yml",
        "page-2026-12-05T15-16-34-031Z.yml", "page-2026-12-05T15-16-39-419Z.yml",
        "page-2026-12-05T15-16-44-874Z.yml", "page-2026-12-05T15-16-50-336Z.yml",
        "page-2026-12-05T15-16-55-934Z.yml",
    ]
    named_sources = {ROOT / ".playwright-mcp" / name for name in extra_browser_files}
    for image in images:
        source = ROOT / image["sourceToolFile"]
        data = source.read_bytes()
        assert sha(data) == image["sha256"]
        assert data == (MAINTENANCE / image["artifact"]).read_bytes()
        named_sources.add(source)
    cleanup = []
    for source in sorted(named_sources):
        data = source.read_bytes()
        if source.suffix == ".yml":
            assert any(f'heading "{char} —'.encode() in data for char in "価厳慮模独")
        if source.suffix == ".log":
            assert b"57536/favicon.ico" in data
        backup = MAINTENANCE / "browser-generated" / source.name
        put(backup, data)
        cleanup.append({"path": source.relative_to(ROOT).as_posix(), "sha256": sha(data),
                        "bytes": len(data), "backup": backup.relative_to(MAINTENANCE).as_posix()})
    for source in sorted(named_sources):
        assert source.read_bytes() == (MAINTENANCE / "browser-generated" / source.name).read_bytes()
        source.unlink()
    put_json(MAINTENANCE / "browser-cleanup.json", {
        "scope": "Only 22 explicitly named outputs from the stopped owned preview; directory and unrelated files untouched.",
        "files": cleanup,
    })
    for source in sorted(MAINTENANCE.rglob("*")):
        if not source.is_file():
            continue
        relative = source.relative_to(MAINTENANCE)
        assert relative.parts[0] != "delivery", "Unexpected delivery state before closure."
        if relative.parts[0] == "browser-generated" and source.suffix == ".png":
            continue
        put(DEST / relative, source.read_bytes())
    for source in sorted(PROPOSAL.rglob("*")):
        if source.is_file():
            put(DEST / "proposal" / source.relative_to(PROPOSAL), source.read_bytes())
    coordinator_record = COORDINATOR / "partner-note-candidate-03538fef-verification.json"
    data = coordinator_record.read_bytes()
    assert sha(data) == "dadfdde82de2cb8d77ab28594cdb6812d0dfa8fb3f5483121d1b81cc74e19d83"
    put(DEST / "coordinator-candidate-verification.json", data)
    render = json.loads((DEST / "render-inputs.json").read_bytes())
    for row in render["cases"]:
        original = (DEST / "proposal" / "rendered" / row["page"]).read_bytes()
        current = (DEST / "preview" / row["page"]).read_bytes()
        response = (DEST / "proposal" / "rendered" / row["page"].replace(".html", ".github.html")).read_bytes()
        assert sha(original) == row["originalWrapperSha256"]
        assert sha(current) == row["wrapperSha256"]
        assert sha(response) == row["githubResponseSha256"]
        assert original.replace(b"20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3",
                                b"e7c9cc7f8b3d4b4bc819bec67b17c82b92bbe7d7") == current
    scripts = ["partner_notes_check.py", "partner_notes_packet.py", "partner_notes_review_receipt.py",
               "partner_notes_publish.py", "partner_notes_archive.py", "b201-publication-effective.py",
               "b188_ci_run.py"]
    for name in scripts:
        put(DEST / "scripts" / name, (FILES / name).read_bytes())
    put_json(DEST / "provenance.json", {
        "snapshot": SNAPSHOT,
        "reportSha256": reconciliation["review"]["reportSha256"],
        "reconciliationSha256": sha((DEST / "reconciliation.json").read_bytes()),
        "reviewPacketInventorySha256": sha((DEST / "review-packet" / "inventory.json").read_bytes()),
        "scope": "Exact original report, exposed tool results, bound source documents and real captured images. No prompts or assistant reasoning.",
        "historicalRecords": "proposal/ retains the coordinator's earlier unpublished status and failed output-save record unchanged; current rendering/review acceptance is separate.",
        "scripts": "Session-specific reproducibility records, not general repository tooling. The B201 helper is imported only for generic exact-commit delivery functions.",
        "imageDeduplication": "The ten binary assets are in images/. Original generated filenames and hashes remain in image-bindings.json and browser-cleanup.json.",
    })
    inventory = {
        path.relative_to(DEST).as_posix(): {"sha256": sha(path.read_bytes()), "bytes": path.stat().st_size}
        for path in sorted(DEST.rglob("*")) if path.is_file()
    }
    put_json(DEST / "capture-inventory.json", {
        "snapshot": SNAPSHOT, "files": inventory, "fileCount": len(inventory),
        "scope": "Immutable closure files, excluding this self-inventory and later publication receipts.",
    })
    print(json.dumps({"snapshot": SNAPSHOT, "archivedFiles": len(inventory),
                      "archivedBytes": sum(r["bytes"] for r in inventory.values()),
                      "ownedBrowserOutputsRemoved": len(cleanup)}, indent=2))


if __name__ == "__main__":
    main()
