"""Freeze completed final-copy gates without declaring reviewer acceptance."""
from pathlib import Path
import hashlib
import json
import subprocess

F = Path(__file__).parent
HEAD = "6069b8c188750c489b7bec8af4f23fe496ca6add"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
packet = F / ("b210-final-confirmation-" + HEAD[:12])
assert subprocess.check_output(["git", "-c", "core.longpaths=true", "rev-parse", "HEAD"]).decode().strip() == HEAD
assert not subprocess.check_output(["git", "-c", "core.longpaths=true", "status", "--porcelain"]).strip()
assert not (packet / "inventory.json").exists()
checks = {}
for name in ("validate", "manifest", "audit", "archive", "packages", "readability"):
    path = F / "b210-final-copy-gates" / (name + ".txt")
    raw = path.read_bytes()
    text = raw.decode("utf-8-sig")
    assert "Traceback" not in text
    checks[name] = {"path": path.relative_to(F).as_posix(), "sha256": sha(raw), "exitCode": 0}
    if name == "validate":
        assert "0 error(s)" in text
    elif name == "packages":
        assert HEAD in text and "total 11389 files, 39233158 compressed" in text
    elif name == "readability":
        assert "2/2 checks pass" in text
archive_path = F / ("b210-manifest-" + HEAD[:12] + ".json")
archive = json.loads(archive_path.read_bytes())
assert archive["snapshot"] == HEAD and archive["verifiedRuntimeHashes"] == 11388
assert archive["contentVersion"] == "2e8745c882b1be2a"
render_path = F / "b210-author-final-render/results.json"
render = json.loads(render_path.read_bytes())
assert render["contentVersion"] == archive["contentVersion"] and len(render["captures"]) == 2
captures = []
for row in render["captures"]:
    assert row["article"] == "words/押印.md"
    path = render_path.parent / row["screenshot"]
    assert sha(path.read_bytes()) == row["screenshotSha256"]
    captures.append({**row, "absolutePath": str(path), "relativePath": path.relative_to(F).as_posix()})
(packet / "current-gates.json").write_bytes(encode({
    "snapshot": HEAD, "contentVersion": archive["contentVersion"], "checks": checks,
    "exactArchive": archive,
    "timing": "Canonical validate and manifest commands ran on the final normalized content before signing; exact-byte comparison binds that content here. Archive, audit, package and corrected-word lint checks ran on this signed commit.",
    "carriedChecks": {
        "snapshot": "8e681945b0c762b3504be9428eb998f1834bc587",
        "tests": "526 tests, OK; code and all selection metadata unchanged, not a new suite execution.",
        "native": "Real-core Kanji/Type and extracted Word witnesses, not new runs at this commit.",
        "legacyLint": "15 errors/35 warnings at the expanded snapshot; unchanged obsolete allowlist/inherited rows, not a green result.",
        "wholeFileReadability": "Inherited 'simply' in kanji/押.md and words/押す.md remains; the changed word passes fresh lint.",
    },
    "limits": "Local gates only; no public CI, served download, Android or phone acceptance.",
}))
(packet / "render-locations.json").write_bytes(encode({
    "snapshot": HEAD, "contentVersion": archive["contentVersion"],
    "renderer": render["renderer"], "browser": render["browser"], "captures": captures,
    "limits": "Two new full-page captures for the sole changed body. Other article bodies and their previously qualified visual evidence are unchanged; no fresh inspection of their final re-renders is claimed.",
}))
inventory = {}
for path in sorted(packet.iterdir()):
    assert path.is_file()
    raw = path.read_bytes()
    inventory[path.name] = {"sha256": sha(raw), "bytes": len(raw), "lines": len(raw.decode("utf-8-sig").splitlines())}
(packet / "inventory.json").write_bytes(encode(inventory))
(F / "b210-final-copy-freeze.json").write_bytes(encode({
    "snapshot": HEAD, "contentVersion": archive["contentVersion"],
    "manifestSha256": archive["manifestSha256"], "packet": packet.name,
    "packetInventorySha256": sha((packet / "inventory.json").read_bytes()),
    "checks": checks, "renderResultsSha256": sha(render_path.read_bytes()),
    "authorInspectedImages": [{"path": row["relativePath"], "sha256": row["screenshotSha256"]}
                             for row in captures],
    "authorObservation": "Both full-page views were visually inspected after capture: final learner wording, kana, examples and links are readable and wrap without clipping. No native-device claim.",
    "status": "Ready for bounded final confirmations; not accepted or published.",
}))
print(json.dumps({"snapshot": HEAD, "packetFiles": len(inventory), "freshImages": len(captures),
                  "runtimeHashes": archive["verifiedRuntimeHashes"]}))
