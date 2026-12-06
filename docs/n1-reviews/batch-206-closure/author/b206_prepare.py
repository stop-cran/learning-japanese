"""Seal the private B206 source-backed draft without installing or publishing it."""
from pathlib import Path
import hashlib
import json
import posixpath
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
RESEARCH, DRAFT = F / "b206-research", F / "b206-draft-v1"
OUT = F / "b206-prepared-v1"
BASE = "12d2748770667f2a39a975d090d441b1b11e4733"
SELECTION_BASE = "20e595c19eafc868c33585278e17019ec2756234"
MEMBERS = list("奎嬉孟宏宥")
RETAINED = ["kanji/春.md", "kanji/壮.md", "words/うれしい.md"]
sys.path.insert(0, str(ROOT / "tools"))
import generate_strokes
from audit_n1_batch import metadata, reused_changes, teachable_lexical_pair


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def git(name, ref=BASE):
    return subprocess.check_output(["git", "show", f"{ref}:{name}"], cwd=ROOT)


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
selection = json.loads((RESEARCH / "author-selection-v2.json").read_bytes())
decisions = json.loads((RESEARCH / "author-decisions.json").read_bytes())
baseline = json.loads((RESEARCH / "baseline.json").read_bytes())
assert selection["baseCommit"] == decisions["baseCommit"] == BASE
assert selection["selectionBase"] == decisions["selectionBase"] == baseline["baseCommit"] == SELECTION_BASE
assert selection["members"] == MEMBERS
manifest = json.loads(git("manifest.json"))
assert git("manifest.json") == git("manifest.json", SELECTION_BASE)
source = json.loads(git("docs/n1-sources/source-index.json"))
by_kanji = {row["kanji"]: row for row in source}
pending = [row for row in source if row["statusAtFreeze"] == "pending"]
absent = [row for row in pending if row["article"] not in manifest["files"]]
assert (len(source), len(pending), len(absent)) == (1232, 1228, 173)
for name in ("source-index.json", "baseline-word-candidates.json"):
    rel = "docs/n1-sources/" + name
    assert git(rel) == git(rel, SELECTION_BASE)
    assert (ROOT / "docs" / "n1-sources" / name).read_bytes().replace(b"\r\n", b"\n") == git(rel).replace(b"\r\n", b"\n")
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
        bindings[eid] = {"sha256": sha(raw), "bytes": len(raw), "roles": ["complete-target-written-family"]}
assert len(families) == 55
context_records, overlaps, all_articles = [], [], {}
for folder in (F / "b206-preselection" / "comparison-context",
               RESEARCH / "additional-label-context", RESEARCH / "seasonal-context"):
    context = json.loads((folder / "inventory.json").read_bytes())
    assert context["baseCommit"] == BASE and context["dictionaryGzipSha256"] == sha(pin.read_bytes())
    assert context["entriesScanned"] == 219335
    for eid, binding in context["familyBindings"].items():
        raw = (folder / (eid + ".xml")).read_bytes()
        assert sha(raw) == binding["sha256"] and len(raw) == binding["bytes"]
        if eid in families:
            assert families[eid] == raw, (eid, "overlap bytes disagree")
            overlaps.append({"entryId": eid, "context": folder.name, "sha256": sha(raw)})
            bindings[eid]["roles"].append("complete-comparison-family")
        else:
            families[eid] = raw
            bindings[eid] = {**binding, "roles": ["complete-comparison-family"]}
    for row in context["articles"] + context.get("kanji", []):
        raw = git(row["article"])
        assert sha(raw.replace(b"\r\n", b"\n")) == row["sha256"], row["article"]
        row["baseGitRawSha256"] = sha(raw)
        row["baseGitCRLFCount"] = raw.count(b"\r\n")
        if row["article"] in all_articles:
            assert all_articles[row["article"]]["sha256"] == row["sha256"]
        all_articles[row["article"]] = row
    context_records.append(context)
assert len(families) == 89 and len(overlaps) == 2
assert len(all_articles) == 102
entries = {eid: ET.fromstring(raw) for eid, raw in families.items()}

old_proposed = json.loads((F / "b206-preselection" / "proposed-kanji.json").read_bytes())
existing_titles = {metadata(ROOT, name)["title"] for name in manifest["files"]
                   if name.startswith("kanji/") and name.endswith(".md")}
for c in MEMBERS:
    name = f"kanji/{c}.md"
    meta = metadata(DRAFT, name)
    expected = {**old_proposed[c], "quiz_exclusions": selection["cards"][c]["quiz_exclusions"]}
    assert meta == expected, (c, "draft metadata differs from the revised selection")
    assert name not in manifest["files"] and meta["title"] not in existing_titles
    for field in ("kanji", "strokes", "radical", "radicalNumber", "onyomi", "kunyomi"):
        assert meta[field] == by_kanji[c]["metadata"][field], (c, field)
assert len({metadata(DRAFT, f"kanji/{c}.md")["title"] for c in MEMBERS}) == len(MEMBERS)
assert sum(len(selection["cards"][c]["quiz_exclusions"]) for c in MEMBERS) == 56
new_words, reused_words = {}, {}
for chosen in selection["selections"]:
    name, word, eid = chosen["article"], chosen["spelling"], chosen["entryId"]
    meta, entry = metadata(DRAFT, name), entries[eid]
    assert meta["reading"] == chosen["reading"]
    k = next(e for e in entry.findall("k_ele") if e.findtext("keb") == word)
    r = next(e for e in entry.findall("r_ele") if e.findtext("reb") == meta["reading"])
    assert not k.findall("ke_inf") and not r.findall("re_inf")
    for sense in [chosen["senseNumber"], *chosen.get("additionalSenseNumbers", [])]:
        assert teachable_lexical_pair(entry, word, meta["reading"], sense)
        flags = [node.text for node in entry.findall("sense")[sense - 1].findall("misc")]
        assert not any(term in flag.lower() for flag in flags
                       for term in ("archaic", "obsolete", "rare", "irregular"))
    row = {"metadata": meta, "entryId": eid, "supportSpelling": word,
           "writtenPriority": [n.text for n in k.findall("ke_pri")],
           "readingPriority": [n.text for n in r.findall("re_pri")]}
    if chosen.get("reuse"):
        assert name in manifest["files"] and meta == metadata(ROOT, name)
        assert meta["word"] == meta["reading"] == "うれしい" and meta["jlpt"] == 4 and meta["kanji"] == []
        reused_words[name] = row
    else:
        assert meta["word"] == word and "jlpt" not in meta and name not in manifest["files"]
        assert meta["kanji"] == list(dict.fromkeys(c for c in word if "\u4e00" <= c <= "\u9fff"))
        assert all(c in MEMBERS or f"kanji/{c}.md" in manifest["files"] for c in meta["kanji"])
        assert all(f"words/{other}.md" in manifest["files"] for other in meta.get("quiz_exclusions", []))
        assert meta["quiz_exclusions"] == decisions["wordGuards"][word]["pairs"]
        new_words[name] = row
assert len(new_words) == 4 and len(reused_words) == 1
retained = {}
for name in RETAINED:
    old = git(name).decode().replace("\r\n", "\n")
    new = (DRAFT / name).read_text("utf-8")
    assert old.split("---", 2)[1] == new.split("---", 2)[1], name
    reused_changes(old, new, [{"before": old, "after": new}])
    retained[name] = {"baseGitSha256": sha(git(name)), "draftSha256": sha(new.encode()),
                      "metadataUnchanged": True}
available = set(manifest["files"]) | {p.relative_to(DRAFT).as_posix() for p in DRAFT.rglob("*.md")}
for path in DRAFT.rglob("*.md"):
    name, text = path.relative_to(DRAFT).as_posix(), path.read_text("utf-8")
    for target in re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", text):
        if target.startswith("https://"):
            continue
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(name), target.split("#")[0]))
        assert resolved in available, (name, target)
    if name.startswith("kanji/") and name not in RETAINED:
        assert "[KANJIDIC2](https://www.edrdg.org/wiki/index.php/KANJIDIC_Project)" in text
    meta = metadata(DRAFT, name)
    for c in meta.get("kanji", []) if name.startswith("words/") else []:
        if f"kanji/{c}.md" in available:
            assert f"../kanji/{c}.md" in text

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
    "baseCommit": BASE, "selectionBase": SELECTION_BASE, "entryIds": sorted(entries, key=int),
    "xmlSha256": sha(packet), "dictionaryGzipSha256": sha(pin.read_bytes()),
    "dictionaryXmlSha256": "8e1c2077467b19554cfeb6def63a7bebfca0e81fe831a13706c24fe062f03d20",
    "entriesScanned": 219335, "familyBindings": bindings, "overlaps": overlaps,
    "inspection": {"completeFamiliesRead": 89, "knownCompleteFamiliesRead": sorted(entries, key=int),
                   "pendingEntryIds": [], "scope": decisions["reads"]},
})
record(OUT / "stroke-evidence.json", strokes)
record(OUT / "comparison-context.json", context_records)
for name in ("author-selection.json", "author-selection-v2.json", "author-decisions.json",
             "publisher-observations.json", "incoming-source-addendum.json",
             "replacement-source-addendum.json", "baseline.json", "baseline-integration.json", "frozen-rows.json"):
    preserve(OUT / name, (RESEARCH / name).read_bytes())
probe_bindings = {}
for name, expected_exit in (("b206-native-preselection-reading-v1", 0),
                            ("b206-native-preselection-word-reading-v1", 1),
                            ("b206-native-preselection-word-reading-v2", 0)):
    raw = (F / name / "report.json").read_bytes()
    report = json.loads(raw)
    assert report["exitCode"] == expected_exit and report["contentBase"] == BASE
    assert sha((F / name / "stdout.tsv").read_bytes()) == report["stdoutSha256"]
    probe_bindings[name] = {"reportSha256": sha(raw), "exitCode": report["exitCode"],
                            "stdoutSha256": report["stdoutSha256"]}
record(OUT / "receipt.json", {
    "status": "private-author-draft-not-review-or-publication", "baseCommit": BASE,
    "selectionBase": SELECTION_BASE, "members": MEMBERS,
    "sourceIndexGitSha256": sha(git("docs/n1-sources/source-index.json")),
    "baselineCandidatesGitSha256": sha(git("docs/n1-sources/baseline-word-candidates.json")),
    "authorSelectionSha256": sha((RESEARCH / "author-selection-v2.json").read_bytes()),
    "authorDecisionsSha256": sha((RESEARCH / "author-decisions.json").read_bytes()),
    "wholeWrittenTargetFamilies": 55, "completePacketFamilies": len(entries),
    "completeComparisonArticles": len(all_articles),
    "newWords": new_words, "reusedWords": reused_words, "retained": retained,
    "strokeEvidence": strokes, "nativePreselection": probe_bindings,
    "nativePreselectionLimit": "Metadata-only fixtures. Preserve the failed孟子 run and passing replacement separately; installed candidate gates remain pending.",
    "draftFiles": {p.relative_to(DRAFT).as_posix(): sha(p.read_bytes())
                   for p in sorted(DRAFT.rglob("*")) if p.is_file()},
    "limits": decisions["limits"],
})
assert len(json.loads((OUT / "receipt.json").read_bytes())["draftFiles"]) == 17
assert not subprocess.check_output(["git", "status", "--porcelain"])
print(json.dumps({"newKanji": 5, "newWords": 4, "reusedWords": 1, "retainedKanji": 2,
                  "completeFamilies": len(entries), "comparisonArticles": len(all_articles),
                  "privateStrokeFiles": len(strokes), "retainedMetadataUnchanged": True,
                  "published": False}, ensure_ascii=False))
