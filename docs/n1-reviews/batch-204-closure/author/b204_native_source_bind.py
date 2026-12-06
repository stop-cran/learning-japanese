"""Bind the retained native mechanisms to a freshly observed app main commit."""
from pathlib import Path
from datetime import datetime, timezone
import base64
import hashlib
import json
import subprocess

F = Path(__file__).parent
OUT = F / "b204-native-source-author-v2"
OLD = F / "issue73-supported-integrity-1a6dd734e8ab/native-source"
REPO = "stop-cran/kanji-cards-android"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def api(route):
    return json.loads(subprocess.check_output(["gh", "api", route]))


assert api("user")["login"] == "stop-cran"
revision = api(f"repos/{REPO}/commits/main")["sha"]
paths = {
    "FrontMatter.kt": ("core/src/main/kotlin/io/github/stopcran/kanji/core/content/FrontMatter.kt",
                      OLD / "android/core/src/main/kotlin/io/github/stopcran/kanji/core/content/FrontMatter.kt"),
    "KanjiReadings.kt": ("core/src/main/kotlin/io/github/stopcran/kanji/core/reading/KanjiReadings.kt",
                        OLD / "android/core/src/main/kotlin/io/github/stopcran/kanji/core/reading/KanjiReadings.kt"),
    "QuizBuilder.kt": ("core/src/main/kotlin/io/github/stopcran/kanji/core/quiz/QuizBuilder.kt",
                       F / "b203-native-QuizBuilder.kt"),
    "Words.kt": ("core/src/main/kotlin/io/github/stopcran/kanji/core/words/Words.kt",
                 OLD / "android/core/src/main/kotlin/io/github/stopcran/kanji/core/words/Words.kt"),
}
OUT.mkdir(exist_ok=False)
bindings = {}
for name, (path, retained_path) in paths.items():
    response = api(f"repos/{REPO}/contents/{path}?ref={revision}")
    assert response["encoding"] == "base64" and response["path"] == path
    raw = base64.b64decode(response["content"])
    assert len(raw) == response["size"]
    assert hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() == response["sha"]
    (OUT / name).write_bytes(raw)
    bindings[name] = {
        "path": path, "gitBlob": response["sha"], "bytes": len(raw), "sha256": sha(raw),
        "retainedSha256": sha(retained_path.read_bytes()),
        "byteIdentical": raw == retained_path.read_bytes(),
    }
record = {
    "repository": REPO, "observedMain": revision,
    "retrievedAtUtc": datetime.now(timezone.utc).isoformat(),
    "bindings": bindings,
    "limits": "Four mechanisms only, not full-app or device equivalence. Retained harness stand-ins and prefix extraction remain separately disclosed.",
}
(OUT / "receipt.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                  "utf-8", newline="\n")
assert all(row["byteIdentical"] for row in bindings.values()), bindings
print(json.dumps({"observedAppMain": revision, "byteIdenticalNativeFiles": list(bindings)}))
