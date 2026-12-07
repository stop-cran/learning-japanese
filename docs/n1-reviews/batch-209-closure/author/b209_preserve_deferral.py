"""Preserve the exact unpublished six-member draft before deferring 悌."""
from pathlib import Path
from datetime import datetime, timezone
import gzip
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "48921d4f1b586fd53e14c2e9c91a31f3487a2a3f"
OUT = F / "b209-pre-deferral"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
assert not OUT.exists()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
manifest = (ROOT / "manifest.json").read_bytes()
assert json.loads(manifest)["contentVersion"] == "e9f820e791a54c52"
inventory = json.loads((F / "b209-draft-v2" / "inventory.json").read_bytes())
for name, row in inventory.items():
    assert sha(ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")) == row["sha256"]
paths = ["kanji/悌.md", "words/悌.md", "strokes/悌.json"]
tracked = subprocess.check_output(["git", "ls-files", "-z", "--", *paths])
assert tracked == b"", "Only this session's unpublished additions may be withdrawn"
OUT.mkdir()
bindings = {}
sources = sorted(path.relative_to(ROOT).as_posix() for path in
                 (ROOT / "docs" / "n1-sources").glob("batch-209-*"))
assert len(sources) == 6
for name in [*paths, *sources, "manifest.json"]:
    raw = ROOT.joinpath(*name.split("/")).read_bytes()
    destination = OUT.joinpath(*name.split("/"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(raw)
    bindings[name] = {"sha256": sha(raw), "bytes": len(raw)}
pin = F / "n1-inputs" / "JMdict_e.gz"
assert sha(pin.read_bytes()) == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
entry_raw = None
with gzip.open(pin, "rb") as stream:
    for _, entry in ET.iterparse(stream, events=("end",)):
        if entry.tag == "entry":
            if entry.findtext("ent_seq") == "1581930":
                entry_raw = ET.tostring(entry, encoding="utf-8")
                break
            entry.clear()
assert entry_raw is not None
(OUT / "entry-1581930.xml").write_bytes(entry_raw)
native = (F / "b209-reverse-tei-native-v1" / "stdout.tsv").read_text("utf-8")
assert "reading\tpartial-with-donor\t4\t64\t64\t4\t" in native
assert "reading\tpartial-without-donor\t3\t64\t0\t4\t" in native
assert "reading\tpartial-reciprocal-meaning-exclusions\t4\t64\t64\t4\t" in native
record = {
    "recordedAtUtc": datetime.now(timezone.utc).isoformat(),
    "baseCommit": BASE, "withdrawnMember": "悌", "sourceRow": 364,
    "priorDraftContentVersion": "e9f820e791a54c52",
    "bindings": bindings, "additionalCompleteFamily": {
        "entryId": "1581930", "path": "entry-1581930.xml", "sha256": sha(entry_raw),
        "pin": "continuation-20261201", "format": "Complete expanded ElementTree entry, not an original XML byte slice",
    },
    "sourceEvidence": {
        "pinned": "Family 1581930 recognizes 弟/てい alongside おとうと; its younger-brother sense is not restricted away from てい.",
        "publisherUrl": "https://kotobank.jp/word/%E5%BC%9F-453236",
        "headingsInspected": ["Digital Daijisen: てい【弟】 (lexical, not 漢字項目)",
                              "Nihon Kokugo Daijiten: てい【弟】"],
        "paraphrase": "Both lexical headings include the younger-brother use. The latter also records pupil, humble self-reference and a 悌 sense. No full publisher entry is copied.",
    },
    "native": {
        "directory": "b209-reverse-tei-native-v1",
        "reportSha256": sha((F / "b209-reverse-tei-native-v1" / "report.json").read_bytes()),
        "stdout": native,
        "boundaries": "The full corpus produced zero sampled exposures. The controlled partial pool produced 64/64 with the donor, zero without/after removal, and 64/64 despite reciprocal meaning exclusions. UI/scheduler reachability was not tested.",
    },
    "ruling": "Defer 悌 and its unpublished word/stroke files from B209. Preserve the genuine reading rather than label it wrong or add a meaning exclusion that the reading selector ignores.",
    "alternatives": [
        "孝悌 is a real untagged family but requires absent, out-of-roster 孝; the current supporting-word contract requires other constituents to have cards or join the batch.",
        "悌順 is pinned as archaic, so it is not silently promoted to the model merely to avoid the donor.",
        "A supported word-reading ambiguity mechanism or an explicitly approved constituent/scope decision could unblock 悌 later.",
    ],
    "costIfWrong": "Conservative deferral delays one valid character; no accepted card, word identity or progress is removed.",
    "status": "Deferral recorded before withdrawing runtime drafts. Other five members continue; no publication or independent review is claimed.",
}
(OUT / "deferral.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                  "utf-8", newline="\n")
selection = json.loads((F / "b209-draft-v2" / "selection.json").read_bytes())
print(json.dumps({"preserved": len(bindings), "selectionFields": list(selection),
                  "withdrawnRuntimePaths": paths, "deliveredCountUnchanged": 1071}, ensure_ascii=False))
