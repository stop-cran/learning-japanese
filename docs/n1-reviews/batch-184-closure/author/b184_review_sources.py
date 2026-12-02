"""Preserve the initial candidate and collect bounded review-response evidence."""
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
initial = "f06d8352310f72560222583d65a901f83af8e2b9"
base = "abd7c9422127f3d1b53e0df03548816948849403"


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.quotepath=false", "-c", "core.autocrlf=false", *args])


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


assert git("rev-parse", "HEAD").decode().strip() == initial
assert not git("status", "--porcelain").strip()
preserved = files / "b184-before-review-corrections"
assert not preserved.exists()
paths = git("diff", "--name-only", base, initial).decode().splitlines()
assert len(paths) == 61
payloads = [("runtime/" + name, git("show", initial + ":" + name)) for name in paths]
proofs = (
    "b184-local-proofs.json", "b184-reverse-kanji.json", "b184-word-reading-proof.json",
    "b184-meaning-regressions.json", "b184-kanji-meaning-proof.json",
    "b184-sulfur-regression.json", "b184-native-source.json",
    "b184-meaning-label-dossier.json", f"b184-manifest-{initial[:12]}.json",
    f"b184-package-check-{initial[:12]}.txt",
)
payloads += [("proofs/" + name, (files / name).read_bytes()) for name in proofs]
for directory in ("b184-gates-prefreeze", "b184-gates-review-supplement"):
    payloads += [(directory + "/" + p.name, p.read_bytes())
                 for p in sorted((files / directory).iterdir()) if p.is_file()]
for reviewer in ("claude", "gpt", "grok"):
    for suffix in (".md", "-receipt.json", "-trace.json"):
        name = reviewer + "-initial" + suffix
        payloads.append(("reviews/" + name, (files / "b184-review-runs" / name).read_bytes()))
captured = {}
for name, data in payloads:
    target = preserved / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    captured[name] = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
save(preserved / "binding.json", {
    "snapshot": initial, "base": base, "files": captured,
    "processDeviation": "The initial Claude run made three simultaneous web calls in one response. All three were denied for lack of interactive permission. Its failed seriality assertion is preserved; this run is not described as tool-serial.",
})

ids = ["1181860", "1192270", "1311060", "1409390", "1415470",
       "1415490", "1421500", "1604730", "2839304"]
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

xml = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
              pinned_hash("continuation-20261201"), ids)
evidence = files / "b184-review-evidence"
evidence.mkdir()
(evidence / "families.xml").write_bytes(xml)
save(evidence / "selection.json", {"entryIds": ids, "pin": "continuation-20261201"})
for entry in ET.fromstring(xml):
    print(ET.tostring(entry, encoding="unicode"))
print(json.dumps({"capturedFiles": len(captured), "runtimePaths": len(paths),
                  "completeReviewFamilies": len(ids)}))
