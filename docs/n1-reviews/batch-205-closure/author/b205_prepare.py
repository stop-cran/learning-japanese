"""Seal the private B205 draft, exact source packet and generated strokes."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
RESEARCH, DRAFT = F / "b205-research", F / "b205-draft-v1"
OUT = F / "b205-prepared-v2"
BASE = "03ab49d3433cd84540495b3de317877f33a68f0f"
MEMBERS = list("叶哉啄喬嘉圭")
RETAINED = list("快木納角")
sys.path.insert(0, str(ROOT / "tools"))
import generate_strokes
from audit_n1_batch import metadata, reused_changes, teachable_lexical_pair


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def git(name):
    return subprocess.check_output(["git", "show", f"{BASE}:{name}"], cwd=ROOT)


def preserve(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        assert path.read_bytes() == raw, path
    else:
        path.write_bytes(raw)


def record(path, value):
    preserve(path, (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode())


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not subprocess.check_output(["git", "status", "--porcelain"])
assert not OUT.exists(), "Keep each sealed preparation immutable"
selection = json.loads((RESEARCH / "author-selection.json").read_bytes())
decisions = json.loads((RESEARCH / "author-decisions.json").read_bytes())
baseline = json.loads((RESEARCH / "baseline.json").read_bytes())
preselection = json.loads((F / "b205-preselection" / "receipt.json").read_bytes())
assert selection["baseCommit"] == selection["selectionBase"] == decisions["baseCommit"] == BASE
assert selection["members"] == MEMBERS
assert preselection["authorSelectionSha256"] == sha((RESEARCH / "author-selection.json").read_bytes())
manifest = json.loads(git("manifest.json"))
source = json.loads(git("docs/n1-sources/source-index.json"))
by_kanji = {row["kanji"]: row for row in source}
pending = [row for row in source if row["statusAtFreeze"] == "pending"]
absent = [row for row in pending if row["article"] not in manifest["files"]]
assert (len(source), len(pending), len(absent)) == (1232, 1228, 179)
for name in ("source-index.json", "baseline-word-candidates.json"):
    assert (ROOT / "docs" / "n1-sources" / name).read_bytes().replace(
        b"\r\n", b"\n") == git("docs/n1-sources/" + name).replace(b"\r\n", b"\n")
pin = F / "n1-inputs" / "JMdict_e.gz"
assert sha(pin.read_bytes()) == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
families, bindings = {}, {}
for path in sorted(RESEARCH.glob("families-*.txt")):
    for block in re.split(r"^===== Complete pinned JMdict family ", path.read_text("utf-8"), flags=re.M)[1:]:
        header, xml = block.split("\n", 1)
        eid, expected = re.fullmatch(r"(\d+); SHA256 ([a-f0-9]{64}) =====", header).groups()
        raw = xml.removesuffix("\n").encode()
        assert sha(raw) == expected == baseline["familySha256"][eid]
        assert ET.fromstring(raw).findtext("ent_seq") == eid and eid not in families
        families[eid] = raw
        bindings[eid] = {"sha256": sha(raw), "bytes": len(raw), "role": "complete-target-written-family"}
assert len(families) == 93
context_records = []
for folder in (F / "b205-preselection" / "comparison-context", RESEARCH / "additional-label-context"):
    context = json.loads((folder / "inventory.json").read_bytes())
    assert context["baseCommit"] == BASE and context["dictionaryGzipSha256"] == sha(pin.read_bytes())
    assert context["entriesScanned"] == 219335
    for eid, binding in context["familyBindings"].items():
        raw = (folder / (eid + ".xml")).read_bytes()
        assert sha(raw) == binding["sha256"] and len(raw) == binding["bytes"]
        assert eid not in families, "An overlap must be explicitly reconciled"
        families[eid] = raw
        bindings[eid] = {**binding, "role": "complete-comparison-family"}
    for row in context["articles"]:
        raw = git(row["article"])
        assert sha(raw.replace(b"\r\n", b"\n")) == row["sha256"], row["article"]
        row["baseGitRawSha256"] = sha(raw)
        row["baseGitCRLFCount"] = raw.count(b"\r\n")
    context_records.append(context)
assert len(families) == 120
entries = {eid: ET.fromstring(raw) for eid, raw in families.items()}

proposed = json.loads((F / "b205-preselection" / "proposed-kanji.json").read_bytes())
existing_titles = {metadata(ROOT, name)["title"] for name in manifest["files"]
                   if name.startswith("kanji/") and name.endswith(".md")}
for c in MEMBERS:
    name = f"kanji/{c}.md"
    meta = metadata(DRAFT, name)
    assert meta == proposed[c], (c, "draft metadata differs from the preselection fixture")
    assert name not in manifest["files"] and meta["title"] not in existing_titles
    for field in ("kanji", "strokes", "radical", "radicalNumber", "onyomi", "kunyomi"):
        assert meta[field] == by_kanji[c]["metadata"][field], (c, field)
assert len({metadata(DRAFT, f"kanji/{c}.md")["title"] for c in MEMBERS}) == len(MEMBERS)
new_words = {}
for chosen in selection["selections"]:
    name, word, eid = chosen["article"], chosen["spelling"], chosen["entryId"]
    meta, entry = metadata(DRAFT, name), entries[eid]
    assert meta["word"] == word and meta["reading"] == chosen["reading"] and "jlpt" not in meta
    assert name not in manifest["files"]
    k = next(e for e in entry.findall("k_ele") if e.findtext("keb") == word)
    r = next(e for e in entry.findall("r_ele") if e.findtext("reb") == meta["reading"])
    assert not k.findall("ke_inf") and not r.findall("re_inf")
    for sense in [chosen["senseNumber"], *chosen.get("additionalSenseNumbers", [])]:
        assert teachable_lexical_pair(entry, word, meta["reading"], sense)
        flags = [node.text for node in entry.findall("sense")[sense - 1].findall("misc")]
        assert not any(term in flag.lower() for flag in flags
                       for term in ("archaic", "obsolete", "rare", "irregular"))
    assert meta["kanji"] == list(dict.fromkeys(c for c in word if "\u4e00" <= c <= "\u9fff"))
    assert all(c in MEMBERS or f"kanji/{c}.md" in manifest["files"] for c in meta["kanji"])
    assert all(f"words/{other}.md" in manifest["files"] or other in ("叶える", "叶う")
               for other in meta.get("quiz_exclusions", []))
    new_words[name] = {"metadata": meta, "entryId": eid,
                       "writtenPriority": [n.text for n in k.findall("ke_pri")],
                       "readingPriority": [n.text for n in r.findall("re_pri")]}
assert len(new_words) == 7
retained = {}
for c in RETAINED:
    name = f"kanji/{c}.md"
    old = git(name).decode().replace("\r\n", "\n")
    new = (DRAFT / name).read_text("utf-8")
    assert old.split("---", 2)[1] == new.split("---", 2)[1], name
    reused_changes(old, new, [{"before": old, "after": new}])
    retained[name] = {"baseGitSha256": sha(git(name)), "draftSha256": sha(new.encode()),
                      "metadataUnchanged": True}
assert metadata(DRAFT, "kanji/納.md")["quizOnyomi"] == ["ナッ"]

snapshot = json.loads(git("docs/n1-source-snapshot.json"))
converter = Path(generate_strokes.__file__).read_bytes().replace(b"\r\n", b"\n")
assert sha(converter) == snapshot["kanjivg"]["converter"]["normalizedSha256"]
assert generate_strokes.KANJIVG_REVISION == snapshot["kanjivg"]["revision"]
variants = json.loads((ROOT / "tools" / "order_variants.json").read_bytes())
strokes = []
for c in MEMBERS:
    row = by_kanji[c]
    path = RESEARCH / "strokes" / f"{ord(c):05x}.svg"
    svg = path.read_bytes() if path.exists() else generate_strokes.fetch_svg(c).encode()
    blob = hashlib.sha1(f"blob {len(svg)}\0".encode() + svg).hexdigest()
    assert len(svg) == row["kanjivgInventory"]["size"] and blob == row["kanjivgInventory"]["sha"]
    stroke = generate_strokes.convert(c, svg.decode())
    if c in variants:
        stroke["orderVariants"] = variants[c]
    assert stroke["strokeCount"] == len(stroke["strokes"]) == row["metadata"]["strokes"]
    assert all(len(s["points"]) == generate_strokes.POINTS_PER_STROKE for s in stroke["strokes"])
    raw = (json.dumps(stroke, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
    preserve(path, svg)
    preserve(DRAFT / "strokes" / f"{c}.json", raw)
    strokes.append({"kanji": c, "revision": generate_strokes.KANJIVG_REVISION,
                    "gitBlob": blob, "bytes": len(svg), "sha256": sha(svg),
                    "runtimeSha256": sha(raw), "dictionaryStrokeCount": row["metadata"]["strokes"],
                    "sourceStrokePaths": stroke["strokeCount"],
                    "pointsPerStroke": generate_strokes.POINTS_PER_STROKE,
                    "converterNormalizedSha256": sha(converter)})

OUT.mkdir()
document = ET.Element("JMdict")
for eid in sorted(entries, key=int):
    document.append(entries[eid])
packet = ET.tostring(document, encoding="utf-8", xml_declaration=True) + b"\n"
preserve(OUT / "families.xml", packet)
record(OUT / "lexical-selection.json", {
    "baseCommit": BASE, "entryIds": sorted(entries, key=int), "xmlSha256": sha(packet),
    "dictionaryGzipSha256": sha(pin.read_bytes()),
    "dictionaryXmlSha256": "8e1c2077467b19554cfeb6def63a7bebfca0e81fe831a13706c24fe062f03d20",
    "entriesScanned": 219335, "familyBindings": bindings,
    "inspection": {"completeFamiliesRead": 120, "knownCompleteFamiliesRead": sorted(entries, key=int),
                   "pendingEntryIds": [],
                   "scope": "93 full target families, 24 full comparison families, and three full additional label/table families were read by the author. All28 corresponding comparison articles were read completely. This is not independent review or a whole-dictionary linguistic audit."},
})
record(OUT / "stroke-evidence.json", strokes)
record(OUT / "comparison-context.json", context_records)
for name in ("author-selection.json", "author-decisions.json", "publisher-observations.json",
             "baseline.json", "frozen-rows.json"):
    preserve(OUT / name, (RESEARCH / name).read_bytes())
probe_bindings = {}
for name in ("b205-native-preselection-reading-v1", "b205-native-preselection-word-reading-v3"):
    raw = (F / name / "report.json").read_bytes()
    report = json.loads(raw)
    assert report["exitCode"] == 0 and report["contentBase"] == BASE
    probe_bindings[name] = {"reportSha256": sha(raw), "exitCode": report["exitCode"],
                            "stdoutSha256": report["stdoutSha256"]}
record(OUT / "receipt.json", {
    "status": "private-author-draft-not-review-or-publication", "baseCommit": BASE,
    "members": MEMBERS, "sourceIndexGitSha256": sha(git("docs/n1-sources/source-index.json")),
    "baselineCandidatesGitSha256": sha(git("docs/n1-sources/baseline-word-candidates.json")),
    "authorSelectionSha256": sha((RESEARCH / "author-selection.json").read_bytes()),
    "authorDecisionsSha256": sha((RESEARCH / "author-decisions.json").read_bytes()),
    "preselectionReceiptSha256": sha((F / "b205-preselection" / "receipt.json").read_bytes()),
    "wholeWrittenTargetFamilies": 93, "completePacketFamilies": len(entries),
    "wordsScanned": preselection["primaryArticlesScanned"],
    "selectedFamilySurfacePrimaryHits": preselection["selectedFamilyPrimaryHits"],
    "selectedFamilyBodyHits": preselection["selectedFamilyBodyHits"],
    "newWords": new_words, "retained": retained, "strokeEvidence": strokes,
    "nativePreselection": probe_bindings,
    "priorPreparationFailure": {
        "receiptSha256": sha((F / "b205-prepare-v1-failure.json").read_bytes()),
        "reason": "The original comparison check confused raw Git bytes with normalized manifest hashes. 大木 has31 CRLFs in its committed blob; LF normalization equals both the preserved manifest binding and current content. Raw Git hashes are now retained separately.",
    },
    "nativePreselectionLimit": "Metadata-only candidate fixtures. The earlier additive 納 overlay is explicitly not adopted; current retained metadata is unchanged. Actual candidate gates remain pending.",
    "draftFiles": {p.relative_to(DRAFT).as_posix(): sha(p.read_bytes())
                   for p in sorted(DRAFT.rglob("*")) if p.is_file()},
    "limits": selection["limits"],
})
assert len(json.loads((OUT / "receipt.json").read_bytes())["draftFiles"]) == 23
assert not subprocess.check_output(["git", "status", "--porcelain"])
print(json.dumps({"newKanji": 6, "newWords": len(new_words), "retainedCards": len(retained),
                  "completeFamilies": len(entries), "privateStrokeFiles": len(strokes),
                  "retainedMetadataUnchanged": True, "published": False}, ensure_ascii=False))
