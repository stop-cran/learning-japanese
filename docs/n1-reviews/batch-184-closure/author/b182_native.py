"""Recheck the public native sources against the inspected port bindings."""
import base64
import hashlib
import json
import subprocess
from pathlib import Path

files = Path(__file__).parent
revision = subprocess.check_output(
    ["gh", "api", "repos/stop-cran/kanji-cards-android/commits/main", "--jq", ".sha"]).decode().strip()
assert revision == "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5", "Reinspect changed native source before using the ports."
records = []
for leaf, remote, prior in (
    ("Words.kt", "core/src/main/kotlin/io/github/stopcran/kanji/core/words/Words.kt", "b172-native-Words.kt"),
    ("QuizBuilder.kt", "core/src/main/kotlin/io/github/stopcran/kanji/core/quiz/QuizBuilder.kt", "b181-native-QuizBuilder.kt"),
    ("KanjiReadings.kt", "core/src/main/kotlin/io/github/stopcran/kanji/core/reading/KanjiReadings.kt",
     str(Path.cwd() / "docs/n1-reviews/batch-156-closure/packet/evidence/app-code/KanjiReadings.kt")),
):
    response = json.loads(subprocess.check_output(
        ["gh", "api", f"repos/stop-cran/kanji-cards-android/contents/{remote}?ref={revision}"]))
    assert response["encoding"] == "base64"
    payload = base64.b64decode(response["content"])
    object_sha = hashlib.sha1(b"blob " + str(len(payload)).encode() + b"\0" + payload).hexdigest()
    assert object_sha == response["sha"]
    old = (files / prior).read_bytes()
    identical = payload.replace(b"\r\n", b"\n") == old.replace(b"\r\n", b"\n")
    assert identical, (remote, hashlib.sha256(payload).hexdigest())
    target = files / ("b182-native-" + leaf)
    if target.exists() and target.read_bytes() != payload:
        preserved = files / ("b182-native-" + leaf + ".raw-response")
        if preserved.exists():
            assert preserved.read_bytes() == target.read_bytes()
        else:
            preserved.write_bytes(target.read_bytes())
    target.write_bytes(payload)
    records.append({"path": remote, "gitBlobSha": object_sha,
                    "sha256": hashlib.sha256(payload).hexdigest(),
                    "normalizedSha256": hashlib.sha256(payload.replace(b"\r\n", b"\n")).hexdigest(),
                    "comparedTo": prior, "normalizedIdentical": identical})
record = {
    "revision": revision,
    "files": records,
    "transportCheck": (
        "The initial raw gh response represented KanjiReadings.kt's escaped U+001F separator as "
        "the two characters ^_. The base64-decoded Contents API payload matches its Git blob SHA "
        "and the entire inspected B156 source after line-ending normalization. Preserve the raw "
        "response separately; the observed transport difference is not a native algorithm change."
    ),
    "limits": "Fresh exact-commit Git-blob verification and source comparison, not native execution.",
}
(files / "b182-native-source.json").write_text(json.dumps(record, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(record))
