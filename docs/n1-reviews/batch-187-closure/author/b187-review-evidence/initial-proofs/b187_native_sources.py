"""Verify exact GitHub selector source bytes without running or modifying Android."""
import base64
import hashlib
import json
from pathlib import Path
import subprocess

FILES = Path(__file__).parent
REPO = "stop-cran/kanji-cards-android"


def api(endpoint):
    return json.loads(subprocess.check_output(["gh", "api", endpoint]))


assert api("user")["login"] == "stop-cran"
revision = api(f"repos/{REPO}/commits/main")["sha"]
prior = json.loads((FILES / "b186-native-source.json").read_bytes())
rows = []
for previous in prior["files"]:
    path = previous["path"]
    response = api(f"repos/{REPO}/contents/{path}?ref={revision}")
    assert response["encoding"] == "base64"
    payload = base64.b64decode(response["content"])
    blob = hashlib.sha1(f"blob {len(payload)}\0".encode() + payload).hexdigest()
    assert blob == response["sha"]
    name = Path(path).name
    expected = (FILES / ("b186-native-" + name)).read_bytes()
    assert hashlib.sha256(expected).hexdigest() == previous["sha256"]
    normalized = payload.replace(b"\r\n", b"\n")
    identical = normalized == expected.replace(b"\r\n", b"\n")
    rows.append({
        "path": path, "gitBlobSha": blob,
        "sha256": hashlib.sha256(payload).hexdigest(),
        "normalizedSha256": hashlib.sha256(normalized).hexdigest(),
        "comparedTo": "b186-native-" + name, "normalizedIdentical": identical,
    })
    (FILES / ("b187-native-" + name)).write_bytes(payload)
record = {
    "revision": revision, "files": rows,
    "transportCheck": "Base64-decoded Contents API payloads matched their Git blob SHAs.",
    "limits": "Fresh exact-commit source comparison, not Android or native execution.",
}
(FILES / "b187-native-source.json").write_text(
    json.dumps(record, indent=2) + "\n", "utf-8", newline="\n")
assert all(row["normalizedIdentical"] for row in rows), "Selector changed; inspect before reusing ports"
print(json.dumps(record))
