"""Capture the next bounded source window without selecting learner content."""
import gzip
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "20e595c19eafc868c33585278e17019ec2756234"
MEMBERS = list("奎嬉孟宏宥尭")
OUT = F / "b206-research"
PIN = F / "n1-inputs" / "JMdict_e.gz"
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import lexical_pair, metadata_and_hint
from extract_n1_jmdict import pinned_hash


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def record(name, value):
    (OUT / name).write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n"
    )


assert git("rev-parse", "HEAD").decode().strip() == BASE
assert not git("status", "--porcelain").strip()
assert not OUT.exists()
base = json.loads((F / "b206-baseline.json").read_bytes())
assert base["baseCommit"] == BASE and base["absent"] == 173
assert json.loads((F / "b205-issue-receipt.json").read_bytes())["readBackConfirmed"]
assert json.loads((F / "n1-inventory-publication.json").read_bytes())["publicDeliveryVerified"]
raw_pin = PIN.read_bytes()
assert sha(raw_pin) == pinned_hash("continuation-20261201")
source_raw = git("show", BASE + ":docs/n1-sources/source-index.json")
assert sha(source_raw) == "0d517145b92c19ea4a17ba5aa9ca12c18f408001fdc01f0f7bb1a99659bbe1dd"
source = {row["kanji"]: row for row in json.loads(source_raw)}
manifest = json.loads(git("show", BASE + ":manifest.json"))
for c in MEMBERS:
    assert source[c]["article"] not in manifest["files"]
    assert source[c]["statusAtFreeze"] == "pending" and source[c]["metadata"]["grade"] == "9"

families, by_char, entries_scanned = {}, {c: [] for c in MEMBERS}, 0


def capture(entry):
    global entries_scanned
    entries_scanned += 1
    spellings = [node.text for node in entry.findall("k_ele/keb")]
    hits = [c for c in MEMBERS if any(c in spelling for spelling in spellings)]
    if hits:
        eid = entry.findtext("ent_seq")
        raw = ET.tostring(entry, encoding="utf-8")
        assert eid not in families
        families[eid] = raw
        for c in hits:
            by_char[c].append(eid)


# Wait for the next event so each completed entry has its original parsed tail.
pending = None
with gzip.open(PIN, "rb") as stream:
    for _, node in ET.iterparse(stream, events=("end",)):
        if pending is not None:
            capture(pending)
            pending.clear()
            pending = None
        if node.tag == "entry":
            pending = node
    if pending is not None:
        capture(pending)
        pending.clear()
assert entries_scanned == 219335
assert all(by_char.values())
parsed = {eid: ET.fromstring(raw) for eid, raw in families.items()}

primary_matches, body_matches, primary_articles = [], [], {}
word_count = 0
for name, expected in manifest["files"].items():
    if not name.startswith("words/") or not name.endswith(".md"):
        continue
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert sha(raw) == expected, name
    text = raw.decode("utf-8")
    meta, _ = metadata_and_hint(text)
    word_count += 1
    for eid, entry in parsed.items():
        written = [node.text for node in entry.findall("k_ele/keb")]
        readings = [node.text for node in entry.findall("r_ele/reb")]
        if meta["word"] in written or (
            meta["word"] == meta["reading"] and meta["reading"] in readings
        ):
            primary_matches.append({
                "article": name, "family": eid, "primaryWord": meta["word"],
                "primaryReading": meta["reading"], "kanji": meta.get("kanji", []),
                "writtenPairCompatible": lexical_pair(entry, meta["word"], meta["reading"]),
                "scope": "Identity lead, not a sense or reuse decision.",
            })
            primary_articles[name] = raw
        hits = [word for word in written if word in text]
        if hits:
            body_matches.append({"article": name, "family": eid, "matchedWrittenForms": hits})
assert word_count == 5808

OUT.mkdir()
record("frozen-rows.json", [source[c] for c in MEMBERS])
chunks, current = [], ""
for eid, raw in sorted(families.items(), key=lambda item: int(item[0])):
    block = f"===== Complete pinned JMdict family {eid}; SHA256 {sha(raw)} =====\n{raw.decode()}\n"
    if current and len((current + block).encode()) > 14000:
        chunks.append(current)
        current = ""
    current += block
if current:
    chunks.append(current)
for number, text in enumerate(chunks, 1):
    (OUT / f"families-{number:02d}.txt").write_text(text, "utf-8", newline="\n")
for number, (name, raw) in enumerate(sorted(primary_articles.items()), 1):
    (OUT / f"identity-{number:02d}.txt").write_text(
        f"===== {name}; base {BASE}; normalized SHA256 {sha(raw)} =====\n{raw.decode()}",
        "utf-8", newline="\n",
    )
record("identity-leads.json", {"primary": primary_matches, "body": body_matches})
record("baseline.json", {
    "baseCommit": BASE, "membersUnderInvestigation": MEMBERS,
    "sourceRows": [source[c]["sourceRow"] for c in MEMBERS],
    "frozenReadingRows": sum(len(source[c]["metadata"][k]) for c in MEMBERS
                             for k in ("onyomi", "kunyomi")),
    "delivered": 1055, "remaining": 173,
    "sourceIndexGitBlobSha256": sha(source_raw),
    "dictionaryGzipSha256": sha(raw_pin), "entriesScanned": entries_scanned,
    "familyIdsByKanji": by_char,
    "familySha256": {eid: sha(raw) for eid, raw in families.items()},
    "serialization": "Complete expanded ElementTree entries including parsed tails; not original XML byte slices.",
    "primaryArticlesScanned": word_count, "primaryIdentityCandidates": primary_matches,
    "status": "Source discovery only; complete author reads, publisher checks and selection are pending.",
    "earlierUnresolvedRows": {
        "侃": "Prior lexical/constituent constraint; no new final disposition.",
        "侑": "Prior lexical/constituent constraint; no new final disposition.",
        "勺": "Later shipped-stack priority candidate remains unaccepted; no global impossibility claim.",
        "只": "Later reverse-reading priority candidates remain unaccepted; sparse-pool limitations remain.",
    },
})
record("inventory.json", {
    path.name: {"sha256": sha(path.read_bytes()), "bytes": path.stat().st_size,
                "lines": len(path.read_text("utf-8").splitlines())}
    for path in sorted(OUT.iterdir()) if path.is_file()
})
assert not git("status", "--porcelain").strip()
print(json.dumps({
    "base": BASE, "window": MEMBERS, "completeFamiliesCaptured": len(families),
    "familiesByKanji": {c: len(ids) for c, ids in by_char.items()},
    "familyChunks": len(chunks), "primaryArticlesScanned": word_count,
    "identityCandidates": primary_matches, "bodyHitRecords": len(body_matches),
    "authorReadsComplete": False, "published": False,
}, ensure_ascii=False))
