"""Freeze candidate evidence, not an accepted authoring or publication decision."""
import hashlib
import json
import subprocess
from pathlib import Path

F = Path(__file__).parent
C = F.parent.parent / "08539ac5-45ce-40ef-908f-2cd9a0b6eda3" / "files"
R = Path.cwd()
BASE = "03ab49d3433cd84540495b3de317877f33a68f0f"
MEMBERS = list("叶哉啄喬嘉圭")
sha = lambda b: hashlib.sha256(b).hexdigest()
load = lambda p: json.loads(p.read_bytes())
dump = lambda v: json.dumps(v, ensure_ascii=False, indent=2) + "\n"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
assert load(F / "b204-issue-receipt.json")["readBackConfirmed"] is True
bindings = {
    "n1-current-source-rebind-v1-95faf242.json": "d32e8e15378c751f465f5bc3c66897c0bae29e9f8186ea4ef962c12f3f47ac39",
    "n1-current-source-rebind-addendum-v1-03ab49d3.json": "8af7fe6d06ec44169aeb2004a3c44f32727f670468d3d8cc99c735dcaf05276f",
    "b204-combined-source-ownership-95faf242.json": "7355cbac82df8fac031f6c81a490e00dab38456c6b7752a594d3178e79edfe81",
    "n1-next-name-source-lookups-02-v1-32498175.json": "fb0dbf60bfc9a9902a80b7d6853e9bdd229d528da8b888d1ca8ebf3b448416c2",
    "n1-frontier02-first-four-families-v1-46ef1be9.json": "f553ff40ddad66eec1e09eca73be613128782bc9c43251a3875f6dfd62087ecf",
    "n1-frontier02-last-six-families-v1-46ef1be9.json": "70373fdda63cd16348745a3c6d5127a30e4e4b05d65d0249064e5aab3fb6bdf3",
    "n1-frontier02-first-four-supplement-v1-46ef1be9.json": "e102374a3c5525c0b2c739d549adb43eb84c88e9fa573ec038ee8482da3e4a5d",
    "n1-frontier02-last-six-supplement-v1-46ef1be9.json": "a3bccaa1591af9851784975d08db4d35b1a8e56beb5516c02449e3e1d1c70973",
}
inputs = {}
for name, expected in bindings.items():
    raw = (C / name).read_bytes()
    assert sha(raw) == expected, name
    inputs[name] = json.loads(raw)
rebind = inputs["n1-current-source-rebind-v1-95faf242.json"]
index_blob = subprocess.check_output(["git", "show", BASE + ":docs/n1-sources/source-index.json"])
assert sha(index_blob) == "0d517145b92c19ea4a17ba5aa9ca12c18f408001fdc01f0f7bb1a99659bbe1dd"
index = json.loads(index_blob)
rows = {r["kanji"]: r for r in index}
remaining = [r for r in index if r["statusAtFreeze"] == "pending" and not R.joinpath(*r["article"].split("/")).exists()]
assert len(remaining) == 179 and sum(len(r["metadata"]["onyomi"]) + len(r["metadata"]["kunyomi"]) for r in remaining) == 509
for c in MEMBERS:
    assert rows[c] in remaining and rows[c]["metadata"]["grade"] == "9"
families = {}
by_char = {}
notes = {}
for half in ("first-four", "last-six"):
    source = inputs[f"n1-frontier02-{half}-families-v1-46ef1be9.json"]
    supplement = inputs[f"n1-frontier02-{half}-supplement-v1-46ef1be9.json"]
    for c in MEMBERS:
        if c not in source["requestedFamilies"]:
            continue
        by_char[c] = source["requestedFamilies"][c]
        notes[c] = supplement["rows"][c]
        for identifier in by_char[c]:
            value = source["families"][identifier]
            assert sha(value["xml"].encode()) == value["sha256"]
            assert rebind["familySha256"][identifier] == value["sha256"]
            if identifier in families:
                assert families[identifier] == value
            families[identifier] = value
out = F / "b205-research"
out.mkdir()
(out / "frozen-rows.json").write_text(dump([rows[c] for c in MEMBERS]), "utf-8", newline="\n")
(out / "frontier-dispositions.json").write_text(dump(notes), "utf-8", newline="\n")
chunks, current = [], ""
for identifier, value in sorted(families.items()):
    block = f"===== Complete pinned JMdict family {identifier}; SHA256 {value['sha256']} =====\n" + value["xml"] + "\n"
    if current and len((current + block).encode()) > 14000:
        chunks.append(current)
        current = ""
    current += block
if current:
    chunks.append(current)
for number, text in enumerate(chunks, 1):
    (out / f"families-{number:02}.txt").write_text(text, "utf-8", newline="\n")
baseline = {
    "baseCommit": BASE, "membershipBoundary": "95faf2424db95bc472bd8c2efcfbc87fcb663211",
    "membersUnderInvestigation": MEMBERS, "sourceRows": [rows[c]["sourceRow"] for c in MEMBERS],
    "frozenReadingRows": sum(len(rows[c]["metadata"]["onyomi"]) + len(rows[c]["metadata"]["kunyomi"]) for c in MEMBERS),
    "delivered": 1049, "remaining": 179, "remainingFrozenReadings": 509,
    "sourceIndexGitBlobSha256": sha(index_blob),
    "sourceIndexWorkingTreeSha256": sha((R / "docs" / "n1-sources" / "source-index.json").read_bytes()),
    "sourceWorkingTreeEqualsBlobAfterCRLFNormalization": (R / "docs" / "n1-sources" / "source-index.json").read_bytes().replace(b"\r\n", b"\n") == index_blob,
    "inputs": bindings, "familyIdsByKanji": by_char,
    "familySha256": {k: v["sha256"] for k, v in families.items()},
    "status": "prospective source-bound batch; not authored, independently reviewed, selected for quizzing or published",
    "deferredEarlierRows": {"侃": "prior lexical/constituent constraint", "侑": "prior lexical/constituent constraint",
                            "勺": "retained native valid-seki-as-wrong blocker", "只": "retained reverse-tada reading regression"},
}
(out / "baseline.json").write_text(dump(baseline), "utf-8", newline="\n")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                      "lines": len(p.read_text("utf-8").splitlines())} for p in sorted(out.iterdir())}
(out / "inventory.json").write_text(dump(inventory), "utf-8", newline="\n")
print(json.dumps({"base": BASE, "candidates": MEMBERS, "completeFamilies": len(families), "familyChunks": len(chunks),
                  "frozenReadingRows": baseline["frozenReadingRows"], "published": False}, ensure_ascii=False))
