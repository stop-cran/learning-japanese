"""Verify B204's sources and generate private strokes before integration."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
RESEARCH, DRAFT = F / "b204-research-v3", F / "b204-draft-v3"
BASE = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
MEMBERS = list("佑倖倭偲匡叡")
FAMILIES = F / "next-name-frontier-families-46ef1be9"
REBIND = F / "next-name-frontier-rebind-46ef1be9-expanded"
sys.path.insert(0, str(ROOT / "tools"))
import generate_strokes
from audit_n1_batch import metadata, teachable_lexical_pair
import yaml


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def git(name):
    return subprocess.check_output(["git", "show", f"{BASE}:{name}"], cwd=ROOT)


def preserve(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        assert path.read_bytes() == raw, f"Existing evidence differs: {path}"
    else:
        path.write_bytes(raw)


def record(path, value):
    preserve(path, (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode())


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert changed <= allowed, "Only the bound private draft may be present"
selection = json.loads((RESEARCH / "author-selection.json").read_bytes())
assert selection["baseCommit"] == selection["selectionBase"] == BASE
assert selection["members"] == MEMBERS
source = json.loads(git("docs/n1-sources/source-index.json"))
by_kanji = {row["kanji"]: row for row in source}
manifest = json.loads(git("manifest.json"))
pending = [row for row in source if row["statusAtFreeze"] == "pending"]
absent = [row for row in pending if row["article"] not in manifest["files"]]
assert (len(source), len(pending), len(absent)) == (1232, 1228, 185)
assert [row["kanji"] for row in absent[:10]] == selection["frontier"]
assert all(int(row["metadata"]["grade"]) == 9 for row in absent)
for name in ("source-index.json", "baseline-word-candidates.json"):
    assert ROOT.joinpath("docs", "n1-sources", name).read_bytes().replace(
        b"\r\n", b"\n") == git("docs/n1-sources/" + name).replace(b"\r\n", b"\n")

inventory_raw = (FAMILIES / "inventory.json").read_bytes()
rebind_raw = (REBIND / "rebind.json").read_bytes()
assert sha(inventory_raw) == "fa5c9b5554b29c3eb6562bf7eb9e63734a75eeda69e8fca0ea42a990b3693663"
assert sha(rebind_raw) == "61472a9e4dd368e0d3d1fd69a6719d16b66acdb8419c2cc4b0d1ac56470486d9"
inventory, rebind = json.loads(inventory_raw), json.loads(rebind_raw)
assert inventory["baseCommit"] == rebind["baseCommit"] == BASE
assert inventory["dictionaryGzipSha256"] == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
assert sha((F / "n1-inputs" / "JMdict_e.gz").read_bytes()) == inventory["dictionaryGzipSha256"]
assert inventory["entriesScanned"] == 219335
family_bytes, families = {}, {}
for eid, binding in inventory["families"].items():
    raw = (FAMILIES / f"{eid}.xml").read_bytes()
    assert len(raw) == binding["bytes"] and sha(raw) == binding["sha256"], eid
    entry = ET.fromstring(raw)
    assert entry.findtext("ent_seq") == eid
    family_bytes[eid], families[eid] = raw, entry
assert len(families) == 101 and "1467450" in families

new_words = {}
for chosen in selection["selections"]:
    c, name = chosen["kanji"], chosen["article"]
    assert chosen["sourceRow"] == by_kanji[c]["sourceRow"]
    assert by_kanji[c] == rebind["rows"][c]["frozenSourceRow"]
    assert name not in manifest["files"]
    if ROOT.joinpath(*name.split("/")).exists():
        assert ROOT.joinpath(*name.split("/")).read_bytes() == DRAFT.joinpath(*name.split("/")).read_bytes(), name
    meta = metadata(DRAFT, name)
    assert meta["word"] == chosen["spelling"] and meta["reading"] == chosen["reading"]
    assert "jlpt" not in meta
    entry = families[chosen["entryId"]]
    written = next(e for e in entry.findall("k_ele") if e.findtext("keb") == meta["word"])
    reading = next(e for e in entry.findall("r_ele") if e.findtext("reb") == meta["reading"])
    assert not written.findall("ke_inf") and not reading.findall("re_inf")
    for sense in [chosen["senseNumber"], *chosen.get("additionalSenseNumbers", [])]:
        assert teachable_lexical_pair(entry, meta["word"], meta["reading"], sense)
        flags = [e.text for e in entry.findall("sense")[sense - 1].findall("misc")]
        assert not any(word in flag.lower() for flag in flags for word in ("archaic", "obsolete", "rare", "irregular"))
    assert all(part in MEMBERS or f"kanji/{part}.md" in manifest["files"] for part in meta["kanji"])
    new_words[name] = {
        "metadata": meta, "entryId": chosen["entryId"],
        "writtenPriority": [v.text for v in written.findall("ke_pri")],
        "readingPriority": [v.text for v in reading.findall("re_pri")],
    }
    card = metadata(DRAFT, f"kanji/{c}.md")
    for key in ("kanji", "strokes", "radical", "radicalNumber", "onyomi", "kunyomi"):
        assert card[key] == by_kanji[c]["metadata"][key], (c, key)
    assert card["quizOnyomi"] == chosen["quizOnyomi"]
    assert card["quizKunyomi"] == chosen["quizKunyomi"]
    assert set(chosen["sourceOnly"]) == (
        set(card["onyomi"] + card["kunyomi"]) -
        set(card["quizOnyomi"] + card["quizKunyomi"])
    )
    assert not set(card["distractors"]) & set(card["quiz_exclusions"])
    assert len(card["distractors"]) == len(set(card["distractors"])) == 3
    missing_cards = [v for v in card["distractors"] + card["quiz_exclusions"]
                     if v not in MEMBERS and f"kanji/{v}.md" not in manifest["files"]]
    assert not missing_cards, (c, "missing kanji references", missing_cards)
    assert all(f"words/{v}.md" in manifest["files"] for v in meta.get("quiz_exclusions", []))

family_forms = {
    chosen["entryId"]: (
        {e.text for e in families[chosen["entryId"]].findall("k_ele/keb")},
        {e.text for e in families[chosen["entryId"]].findall("r_ele/reb")},
    )
    for chosen in selection["selections"]
}
identity_hits, words_scanned = [], 0
word_names = [name for name in manifest["files"]
              if name.startswith("words/") and name.endswith(".md")]
assert all("\n" not in name and "\r" not in name for name in word_names)
requests = "".join(f"{BASE}:{name}\n" for name in word_names).encode()
batch_bytes = subprocess.check_output(
    ["git", "cat-file", "--batch"], input=requests, cwd=ROOT)
offset = 0
for name in word_names:
    end = batch_bytes.index(b"\n", offset)
    oid, kind, size = batch_bytes[offset:end].split()
    assert kind == b"blob" and len(oid) == 40
    size = int(size)
    start = end + 1
    raw = batch_bytes[start:start + size]
    assert len(raw) == size and batch_bytes[start + size:start + size + 1] == b"\n"
    assert hashlib.sha1(f"blob {size}\0".encode() + raw).hexdigest().encode() == oid
    offset = start + size + 1
    meta = yaml.safe_load(raw.decode("utf-8-sig").split("---", 2)[1])
    words_scanned += 1
    for eid, (written_forms, reading_forms) in family_forms.items():
        if meta["word"] in written_forms or (
            meta["word"] == meta["reading"] and meta["reading"] in reading_forms
        ):
            identity_hits.append({"article": name, "entry": eid, "metadata": meta, "sha256": sha(raw)})
assert offset == len(batch_bytes)
assert words_scanned == 5795
assert not identity_hits, "A new-support identity needs whole-article adjudication"

snapshot = json.loads(git("docs/n1-source-snapshot.json"))
converter = Path(generate_strokes.__file__).read_bytes().replace(b"\r\n", b"\n")
assert sha(converter) == snapshot["kanjivg"]["converter"]["normalizedSha256"]
assert generate_strokes.KANJIVG_REVISION == snapshot["kanjivg"]["revision"]
variants = json.loads((ROOT / "tools" / "order_variants.json").read_bytes())
stroke_evidence = []
for c in MEMBERS:
    row = by_kanji[c]
    svg_path = RESEARCH / "strokes" / f"{ord(c):05x}.svg"
    svg = svg_path.read_bytes() if svg_path.exists() else generate_strokes.fetch_svg(c).encode()
    blob = hashlib.sha1(f"blob {len(svg)}\0".encode() + svg).hexdigest()
    assert len(svg) == row["kanjivgInventory"]["size"]
    assert blob == row["kanjivgInventory"]["sha"]
    stroke = generate_strokes.convert(c, svg.decode())
    if c in variants:
        stroke["orderVariants"] = variants[c]
    assert stroke["strokeCount"] == len(stroke["strokes"]) == row["metadata"]["strokes"]
    assert all(len(s["points"]) == generate_strokes.POINTS_PER_STROKE for s in stroke["strokes"])
    raw = (json.dumps(stroke, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
    preserve(svg_path, svg)
    preserve(DRAFT / "strokes" / f"{c}.json", raw)
    stroke_evidence.append({
        "kanji": c, "revision": generate_strokes.KANJIVG_REVISION,
        "gitBlob": blob, "bytes": len(svg), "sha256": sha(svg),
        "runtimeSha256": sha(raw), "dictionaryStrokeCount": row["metadata"]["strokes"],
        "sourceStrokePaths": stroke["strokeCount"],
        "pointsPerStroke": generate_strokes.POINTS_PER_STROKE,
        "converterNormalizedSha256": sha(converter),
    })

packet = b"<JMdict>\n" + b"".join(family_bytes.values()) + b"</JMdict>\n"
record(RESEARCH / "investigation-window.json", {
    "baseCommit": BASE, "frontier": selection["frontier"],
    "lookupRows": [by_kanji[c] for c in MEMBERS],
    "setAside": selection["setAside"],
})
record(RESEARCH / "stroke-evidence.json", stroke_evidence)
preserve(RESEARCH / "author-packet" / "families.xml", packet)
record(RESEARCH / "author-packet" / "selection.json", {
    "baseCommit": BASE, "entryIds": list(families), "xmlSha256": sha(packet),
    "dictionaryGzipSha256": inventory["dictionaryGzipSha256"],
    "dictionaryXmlSha256": inventory["dictionaryXmlSha256"],
    "entriesScanned": inventory["entriesScanned"],
    "familyBindings": inventory["families"],
    "scope": "100 complete target-written families plus the distinct 忍ぶ1467450 context family; full author reads occurred in the preceding frontier investigation, not proved by these hashes.",
})
record(RESEARCH / "preparation-navigation-receipt.json", {
    "status": "private-author-draft-not-review-or-publication",
    "baseCommit": BASE, "members": MEMBERS,
    "sourceIndexGitSha256": sha(git("docs/n1-sources/source-index.json")),
    "baselineCandidatesGitSha256": sha(git("docs/n1-sources/baseline-word-candidates.json")),
    "familyInventorySha256": sha(inventory_raw), "rebindSha256": sha(rebind_raw),
    "authorSelectionSha256": sha((RESEARCH / "author-selection.json").read_bytes()),
    "wholeWrittenFamilies": len(families), "wordsScanned": words_scanned,
    "selectedFamilySurfacePrimaryHits": identity_hits,
    "primaryScanLimit": "Exact selected-family written forms and kana-headed readings, not a new whole-corpus linguistic review.",
    "newWords": new_words, "strokeEvidence": stroke_evidence,
    "draftFiles": {p.relative_to(DRAFT).as_posix(): sha(p.read_bytes())
                   for p in sorted(DRAFT.rglob("*")) if p.is_file()},
    "limits": selection["limits"],
})
print(json.dumps({
    "members": MEMBERS, "completeFamilies": len(families),
    "primaryIdentitiesScanned": words_scanned, "identityHits": len(identity_hits),
    "newWords": len(new_words), "privateStrokeFiles": len(stroke_evidence),
    "published": False,
}, ensure_ascii=False))
