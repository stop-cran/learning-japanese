"""Rebind discovery to accepted main without selecting or publishing teaching."""
from pathlib import Path
import gzip
import hashlib
import json
import shutil
import subprocess

F = Path(__file__).parent
ROOT = Path.cwd()
C = Path(r"C:\Users\romanko\.copilot\session-state\08539ac5-45ce-40ef-908f-2cd9a0b6eda3\files")
LOOKUP = C / "name-use-lookup-b201-row-9"
OLD = "e7c9cc7f8b3d4b4bc819bec67b17c82b92bbe7d7"
BASE = "301651e1f6b8dc9adce43fab0da206a3ec9a9089"
OUT = F / "b202-research"


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args], cwd=ROOT)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def write_json(name, value):
    with (OUT / name).open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


assert not OUT.exists(), "Keep existing evidence; do not overwrite a prior capture."
assert not git("status", "--porcelain").strip()
assert git("rev-parse", "HEAD").decode().strip() == BASE
assert git("rev-parse", "origin/main").decode().strip() == BASE
subprocess.run(["git", "merge-base", "--is-ancestor", OLD, BASE], cwd=ROOT, check=True)
delivery_path = F / "partner-notes-maintenance-e7c9cc7f" / "delivery" / "partner-notes-verified-301651e1f6b8.json"
delivery = json.loads(delivery_path.read_bytes())
receipt = json.loads(Path(delivery["receipt"]).read_bytes())
assert delivery["commit"] == receipt["commit"] == BASE
assert receipt["verifiedRuntimeHashes"] == 11243
assert receipt["manifestSha256"] == sha(git("show", BASE + ":manifest.json"))
assert receipt["packages"]["verifiedPublicDownload"]
assert receipt["packages"]["verifiedAfterUpload"]

expected = {
    "lookup-summary.json": "2fd25cdffb7fee886e4bde4e7e459586cd7f20bf162ef714c5ec46bfdf3cfae5",
    "name-use-lookup-from-row-9-candidates.json": "b0615189d444b341373295b6fb137f671d7b70a1b6bc0914ceadb60f29bc9557",
    "name-use-lookup-from-row-9-family-reuse-candidates.json": "ba8985b084113ad264a5e05bdd7778c003e8355ff5cfc699298ff2cb0ff92b4e",
    "name-use-lookup-from-row-9-selection-candidates.json": "8d5d603e28104892e33188350b28a5d4619472d37be990cc27fd5d15c4e42af7",
}
for name, digest in expected.items():
    assert sha((LOOKUP / name).read_bytes()) == digest, name
lookup = json.loads((LOOKUP / "name-use-lookup-from-row-9-candidates.json").read_bytes())
families = json.loads((LOOKUP / "name-use-lookup-from-row-9-family-reuse-candidates.json").read_bytes())
selection = json.loads((LOOKUP / "name-use-lookup-from-row-9-selection-candidates.json").read_bytes())
assert lookup["baseCommit"] == families["baseCommit"] == selection["baseCommit"] == OLD

pin_path = "docs/n1-sources/continuation-20261201-inputs.json"
pin = json.loads(git("show", BASE + ":" + pin_path))["inputs"]["n1-continuation-20261201-JMdict_e.gz"]
compressed = (F / "n1-inputs" / "JMdict_e.gz").read_bytes()
xml = gzip.decompress(compressed)
assert sha(compressed) == pin["sha256"] and len(compressed) == pin["bytes"]
assert sha(xml) == pin["xmlSha256"] and len(xml) == pin["xmlBytes"]
assert lookup["dictionarySha256"] in (pin["sha256"], pin["xmlSha256"])

fixed_paths = [
    "docs/n1-sources/source-index.json",
    "docs/n1-sources/baseline-word-candidates.json",
    "docs/n1-sources/kanjidic2-selected.xml",
    pin_path,
]
assert not git("diff", "--name-only", OLD, BASE, "--", "words", "strokes", *fixed_paths).strip()
changed_cards = git("diff", "--name-only", OLD, BASE, "--", "kanji").decode().splitlines()
assert set(changed_cards) == {"kanji/" + ch + ".md" for ch in "価厳慮模独"}
header_bindings = []
for path in changed_cards:
    before = git("show", OLD + ":" + path)
    after = git("show", BASE + ":" + path)
    before_header = before.split(b"\n---\n", 1)[0]
    after_header = after.split(b"\n---\n", 1)[0]
    assert before.startswith(b"---\n") and before_header == after_header
    header_bindings.append({"path": path, "beforeSha256": sha(before),
                            "afterSha256": sha(after), "headerSha256": sha(after_header)})
assert not git("diff", "--name-only", "--diff-filter=ADR", OLD, BASE, "--", "kanji").strip()

tracked = set(git("ls-tree", "-r", "--name-only", "-z", BASE).decode().split("\0"))
source = json.loads(git("show", BASE + ":docs/n1-sources/source-index.json"))
pending = [row for row in source if row["statusAtFreeze"] == "pending"]
absent = [row for row in pending if row["article"] not in tracked]
assert len(pending) == 1228 and len(absent) == 195
assert all(row["metadata"]["grade"] == "9" for row in absent)
assert absent[:10] == selection["nameUseLookupRows"]
window = absent[:5]
assert "".join(row["kanji"] for row in window) == "之也亘亦亨"

OUT.mkdir()
original = OUT / "original-lookup"
original.mkdir()
for name in expected:
    shutil.copyfile(LOOKUP / name, original / name)
leads = F / "name-use-leads-review.json"
shutil.copyfile(leads, OUT / leads.name)
policy = next(row for row in json.loads((F / "b202-policy-comments.json").read_bytes())
              if row["id"] == 7058679348)
write_json("support-policy-original.json", policy)
write_json("discovery-rebind.json", {
    "baseCommit": BASE,
    "originalLookupBase": OLD,
    "acceptedDelivery": delivery,
    "acceptedDeliverySha256": sha(delivery_path.read_bytes()),
    "acceptedReceiptSha256": sha(Path(delivery["receipt"]).read_bytes()),
    "originalLookupFiles": expected,
    "unchangedSourceFiles": {path: sha(git("show", BASE + ":" + path)) for path in fixed_paths},
    "unchangedTrees": ["words", "strokes"],
    "unchangedKanjiMembership": True,
    "onlyChangedKanji": header_bindings,
    "dictionaryGzipSha256": sha(compressed),
    "dictionaryXmlSha256": sha(xml),
    "publishedAdditions": 1033,
    "nameUseRemaining": 195,
    "joyoRemaining": 0,
    "carryForwardLeadsSha256": sha(leads.read_bytes()),
    "ruling": "Start with the first five name-use rows rather than all ten lookup rows; untagged and restricted uses need individual source and usefulness decisions.",
    "limits": "Rebinding discovery is not selection, linguistic acceptance, reviewer acceptance or publication. Original lookup files retain their original base and bytes."
})
write_json("investigation-window.json", {
    "baseCommit": BASE,
    "lookupRows": window,
    "teachingSelected": [],
    "results": {row["kanji"]: lookup["results"][row["kanji"]] for row in window},
    "familyReuseCandidates": {row["kanji"]: families["families"][row["kanji"]] for row in window},
    "limits": "Investigate these five rows in order. Decide suitable support or an explicit deferral by evidence, not by priority-tag absence alone."
})
print(json.dumps({"baseCommit": BASE, "publishedAdditions": 1033, "remaining": 195,
                  "investigation": [row["kanji"] for row in window],
                  "teachingSelected": [], "output": str(OUT)}, ensure_ascii=False))
