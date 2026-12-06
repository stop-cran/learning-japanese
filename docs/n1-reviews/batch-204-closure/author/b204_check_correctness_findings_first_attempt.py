"""Retained first attempt: incorrectly expected an unsplit KanjiVG frame group."""
import base64
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

F = Path(__file__).parent
BASE = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
SNAPSHOT = "33545cd8713e21c077d80b8c9db8cc82700bb4ff"
sha = lambda value: hashlib.sha256(value).hexdigest()


def git_blob(revision, name):
    return subprocess.check_output(["git", "show", revision + ":" + name])


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == SNAPSHOT
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
api_path = "repos/KanjiVG/kanjivg/contents/kanji/05320.svg"
response = json.loads(subprocess.check_output(["gh", "api", api_path]))
raw = base64.b64decode(response["content"])
assert hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == response["sha"]
root = ET.fromstring(raw)
elements = [
    {"id": node.attrib["id"], "element": node.attrib["{http://kanjivg.tagaini.net}element"]}
    for node in root.iter()
    if "{http://kanjivg.tagaini.net}element" in node.attrib
]
assert [item["element"] for item in elements] == ["匠", "匚", "斤"], elements
existing = {}
for name in ("kanji/助.md", "kanji/救.md"):
    before, current = git_blob(BASE, name), git_blob(SNAPSHOT, name)
    assert before == current
    existing[name] = {
        "presentAtAcceptedBase": True, "unchangedAtCandidate": True,
        "rawGitSha256": sha(current),
        "frontMatter": current.decode("utf-8").split("---", 2)[1].strip().splitlines(),
    }
families = {
    item.findtext("ent_seq"): item
    for item in ET.fromstring(git_blob(SNAPSHOT, "docs/n1-sources/batch-204-jmdict.xml"))
}
applicable = {}
for eid in ("1539010", "1618230", "2427880"):
    entry = ET.tostring(families[eid], encoding="unicode")
    applicable[eid] = {"completeEntry": entry, "serializedSha256": sha(entry.encode())}
    print(entry)
record = {
    "snapshot": SNAPSHOT, "baseCommit": BASE,
    "retrievedAt": datetime.now(timezone.utc).isoformat(),
    "shapeEvidence": {
        "apiPath": api_path, "upstreamBlob": response["sha"], "rawSha256": sha(raw),
        "immutableBlobUrl": "https://api.github.com/repos/KanjiVG/kanjivg/git/blobs/" + response["sha"],
        "elements": elements,
        "scope": "Modern component/shape corroboration for the 匡-versus-匠 comparison, not historical etymology.",
    },
    "supportPremises": existing,
    "applicableCompleteFamilies": applicable,
    "reviewStatus": {
        "F1": "The original 工-in-匠 wording is contradicted by the inspected component tree; correction pending the shared initial reviews.",
        "F2": "Optional precision suggestion; the current article already says that the inferential use is usually written in kana. Keep the two dictionary-entry classifications distinct.",
        "supportDecisions": "Original correctness report must revisit its claim that 佑助 needs a new partner and its unchecked 匡救 partner. Existing components alone do not establish support eligibility.",
    },
    "limits": [
        "No learner file changed, and no publication or final review acceptance is granted.",
        "The separate original review and its process exception remain intact.",
    ],
}
target = F / "b204-correctness-finding-check-v1.json"
assert not target.exists()
target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"elements": elements, "existingPartners": list(existing), "receiptSha256": sha(target.read_bytes())}, ensure_ascii=False))
