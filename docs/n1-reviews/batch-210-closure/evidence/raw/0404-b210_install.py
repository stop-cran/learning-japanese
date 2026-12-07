"""Verify the first B210 draft, convert pinned strokes and preserve its snapshot."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873"
MEMBERS = list("捷捺敦斐於")
OUT = F / "b210-draft-v1"
RETAINED = [f"kanji/{c}.md" for c in "敏押然正義名"]
RETAINED += ["words/惇厚.md", "words/速い.md", "words/押す.md"]
sys.path.insert(0, str(ROOT / "tools"))
import generate_strokes
from audit_n1_batch import metadata_and_hint, support_spelling, teachable_lexical_pair

sha = lambda raw: hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-c", "core.longpaths=true", *args], cwd=ROOT)


def record(path, value):
    assert not path.exists(), path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


def text(name):
    return ROOT.joinpath(*name.split("/")).read_text("utf-8")


assert git("rev-parse", "HEAD").decode().strip() == BASE
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert not OUT.exists()
decisions = json.loads((F / "b210-research-decisions.json").read_bytes())
rulings = json.loads((F / "b210-author-decisions-v1.json").read_bytes())
assert decisions["baseCommit"] == rulings["baseCommit"] == rulings["selectionBase"] == BASE
assert [row["kanji"] for row in decisions["members"]] == MEMBERS
source_bytes = git("show", BASE + ":docs/n1-sources/source-index.json")
source = {row["kanji"]: row for row in json.loads(source_bytes)}
manifest = json.loads(git("show", BASE + ":manifest.json"))
baseline = json.loads((F / "b210-research" / "baseline.json").read_bytes())
assert baseline["baseCommit"] == BASE
assert baseline["sourceIndexGitBlobSha256"] == sha(source_bytes)
pending = [row for row in source.values() if row["statusAtFreeze"] == "pending"]
assert len(pending) == 1228
assert sum(row["article"] not in manifest["files"] for row in pending) == 152

families = {}
for path in sorted((F / "b210-research").glob("families-*.txt")):
    for block in re.split(r"^===== Complete pinned JMdict family ",
                          path.read_text("utf-8"), flags=re.M)[1:]:
        header, xml = block.split("\n", 1)
        eid, digest = re.fullmatch(r"(\d+); SHA256 ([a-f0-9]{64}) =====", header).groups()
        raw = xml.removesuffix("\n").encode()
        assert sha(raw) == digest == baseline["familySha256"][eid]
        assert eid not in families
        families[eid] = ET.fromstring(raw)
assert len(families) == 83
new_words = {row["article"] for row in decisions["members"] if row["newArticle"]}
expected = {f"kanji/{c}.md" for c in MEMBERS} | new_words | set(RETAINED)
changed = set(git("diff", "--name-only", "HEAD", "-z").decode().split("\0"))
changed |= set(git("ls-files", "--others", "--exclude-standard", "-z").decode().split("\0"))
changed.discard("")
assert changed == expected, (changed - expected, expected - changed)
assert len(expected) == 18 and len(new_words) == 4

selections, hints = [], {}
for row in decisions["members"]:
    c, name, eid = row["kanji"], row["article"], row["entryId"]
    spelling, primary, kana = row["spelling"], row["word"], row["reading"]
    senses = [row["senseNumber"], *row["additionalSenseNumbers"]]
    entry = families[eid]
    meta, hint = metadata_and_hint(text(name))
    assert meta["word"] == primary and meta["reading"] == kana
    assert row["newArticle"] == (name not in manifest["files"])
    if row["newArticle"]:
        assert "jlpt" not in meta
    else:
        assert metadata_and_hint(git("show", BASE + ":" + name).decode()) == (meta, hint)
    assert all(teachable_lexical_pair(entry, form, kana, sense)
               for form in {spelling, primary} for sense in senses)
    written = next(node for node in entry.findall("k_ele") if node.findtext("keb") == spelling)
    primary_written = next(node for node in entry.findall("k_ele") if node.findtext("keb") == primary)
    reading = next(node for node in entry.findall("r_ele") if node.findtext("reb") == kana)
    assert not written.findall("ke_inf") and not primary_written.findall("ke_inf")
    assert not reading.findall("re_inf")
    assert c in spelling and f"[{c}](../kanji/{c}.md)" in text(name)
    mapping = {"article": name, "senseNumber": senses[0]}
    if spelling != primary:
        mapping["spelling"] = spelling
    assert support_spelling(mapping, meta, text(name), c, [entry]) == spelling
    assert row["sourceRow"] == source[c]["sourceRow"]
    assert sum(map(len, (row["quizOnyomi"], row["quizKunyomi"]))) == 1
    selections.append({
        "kanji": c, "kind": row["kind"], "sourceReading": row["sourceReading"],
        "spelling": spelling, "reading": kana, "article": name,
        "entryId": eid, "senseNumber": senses[0], "additionalSenseNumbers": senses[1:],
        "newArticle": row["newArticle"], "reuse": not row["newArticle"],
        "writtenPriority": [node.text for node in written.findall("ke_pri")],
        "primaryWrittenPriority": [node.text for node in primary_written.findall("ke_pri")],
        "readingPriority": [node.text for node in reading.findall("re_pri")],
        "senseFlags": {str(i): [node.text for node in entry.findall("sense")[i-1].findall("misc")]
                       for i in senses},
        "rationale": row["rationale"],
    })
    hints[name] = hint

cards, dispositions = {}, []
for row in decisions["members"]:
    c = row["kanji"]
    article = text(f"kanji/{c}.md")
    meta = metadata_and_hint(article)[0]
    frozen = source[c]["metadata"]
    assert source[c]["article"] not in manifest["files"]
    for key in ("kanji", "strokes", "radical", "radicalNumber", "onyomi", "kunyomi"):
        assert meta[key] == frozen[key], (c, key)
    assert meta["jlpt"] == 1 and "grade-9" in meta["tags"]
    assert len(meta["distractors"]) == len(set(meta["distractors"])) == 3
    assert set(meta["distractors"]).isdisjoint(meta["quiz_exclusions"])
    for other in meta["distractors"] + meta["quiz_exclusions"]:
        assert other in MEMBERS or f"kanji/{other}.md" in manifest["files"], (c, other)
    cards[c] = {"sourceRow": source[c]["sourceRow"], "metadata": meta}
    for kind, field, chosen in (("on", "onyomi", "quizOnyomi"), ("kun", "kunyomi", "quizKunyomi")):
        assert meta[chosen] == row[chosen] and set(meta[chosen]) <= set(frozen[field])
        for reading in frozen[field]:
            refs = [s for s in selections if
                    (s["kanji"], s["kind"], s["sourceReading"]) == (c, kind, reading)]
            assert bool(refs) == (reading in meta[chosen]), (c, reading)
            line, = [line for line in article.splitlines() if line.startswith(f"| {reading} |")]
            assert bool(refs) != ("source-only" in line)
            dispositions.append({
                "kanji": c, "kind": kind, "reading": reading,
                "disposition": "selected" if refs else "source-only",
                "supportArticles": [r["article"] for r in refs],
                "sourceOnlyRationale": None if refs else line.split("|", 3)[3].strip().removesuffix("|").strip(),
            })
assert len(dispositions) == 20
assert sum(row["disposition"] == "selected" for row in dispositions) == 5

retained = {}
for name in RETAINED:
    old = git("show", BASE + ":" + name).decode().replace("\r\n", "\n")
    new = text(name)
    assert old != new
    assert metadata_and_hint(old) == metadata_and_hint(new), name
    retained[name] = {
        "baseNormalizedSha256": sha(old.encode()), "draftNormalizedSha256": sha(new.encode()),
        "metadataAndHintsUnchanged": True,
    }

snapshot = json.loads(git("show", BASE + ":docs/n1-source-snapshot.json"))
converter = Path(generate_strokes.__file__).read_bytes().replace(b"\r\n", b"\n")
assert sha(converter) == snapshot["kanjivg"]["converter"]["normalizedSha256"]
assert generate_strokes.KANJIVG_REVISION == snapshot["kanjivg"]["revision"]
variants = json.loads((ROOT / "tools" / "order_variants.json").read_bytes())
strokes, outputs = [], []
for c in MEMBERS:
    svg_path = F / "b210-research" / "strokes" / f"{ord(c):05x}.svg"
    svg = svg_path.read_bytes() if svg_path.exists() else generate_strokes.fetch_svg(c).encode()
    inventory = source[c]["kanjivgInventory"]
    blob = hashlib.sha1(f"blob {len(svg)}\0".encode() + svg).hexdigest()
    assert len(svg) == inventory["size"] and blob == inventory["sha"]
    stroke = generate_strokes.convert(c, svg.decode())
    if c in variants:
        stroke["orderVariants"] = variants[c]
    assert stroke["strokeCount"] == len(stroke["strokes"]) == source[c]["metadata"]["strokes"]
    assert all(len(row["points"]) == generate_strokes.POINTS_PER_STROKE for row in stroke["strokes"])
    raw = (json.dumps(stroke, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
    target = ROOT / "strokes" / f"{c}.json"
    assert not target.exists()
    outputs.append((target, raw, svg_path, svg))
    strokes.append({
        "kanji": c, "gitBlob": blob, "sourceSha256": sha(svg), "runtimeSha256": sha(raw),
        "strokeCount": stroke["strokeCount"], "converterNormalizedSha256": sha(converter),
        "revision": generate_strokes.KANJIVG_REVISION,
    })
for target, raw, svg_path, svg in outputs:
    target.write_bytes(raw)
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    if not svg_path.exists():
        svg_path.write_bytes(svg)

OUT.mkdir()
for name in sorted(expected | {f"strokes/{c}.json" for c in MEMBERS}):
    target = OUT.joinpath(*name.split("/"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n"))
record(OUT / "selection.json", {
    "baseCommit": BASE, "selectionBase": BASE, "members": MEMBERS, "cards": cards,
    "selections": selections, "readingDispositions": dispositions, "retained": retained,
    "typingHints": hints, "strokes": strokes,
    "baselineDelivered": 1076, "baselineRemaining": 152,
    "dictionaryPin": "continuation-20261201", "dictionaryGzipSha256": baseline["dictionaryGzipSha256"],
    "sourceIndexGitBlobSha256": sha(source_bytes), "authorDecisions": rulings,
    "status": "First local author draft. Native diagnostics, independent reviews and publication pending.",
    "limits": [
        "Four selected on readings and one selected kun reading; fifteen qualified source-only rows.",
        "Four new word identities and one reused primary identity; rare 捷い is supplementary recognition only.",
        "Retained metadata, hints, levels, readings and identities are unchanged.",
        "No Android UI, phone or font acceptance; source capture is not independent review."
    ],
})
record(OUT / "inventory.json", {
    p.relative_to(OUT).as_posix(): {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                                 "lines": len(p.read_text("utf-8").splitlines())}
    for p in sorted(OUT.rglob("*")) if p.is_file()
})
print(json.dumps({"snapshot": str(OUT), "kanji": 5, "newWords": 4, "reusedWords": 1,
                  "retainedKanji": 6, "retainedWords": 3, "readingRows": 20,
                  "selected": 5, "sourceOnly": 15, "strokeFiles": 5,
                  "published": False}, ensure_ascii=False))
