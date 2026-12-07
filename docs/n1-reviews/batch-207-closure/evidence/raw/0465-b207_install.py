"""Bind the first installed B207 draft to frozen metadata and pinned sources."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "b9228b49c381aa1ddbd9478e49e4d9996cbe5420"
OUT = F / "b207-draft-v1"
MEMBERS = list("尭峻嵩嶺巌")
RETAINED = ["kanji/別.md", "kanji/分.md", "kanji/水.md", "kanji/壁.md",
            "words/岩.md", "words/峰.md"]
SELECTIONS = [
    ("尭", "on", "ギョウ", "尭尭", "ぎょうぎょう", "尭尭", "1871470", [1]),
    ("峻", "on", "シュン", "峻別", "しゅんべつ", "峻別", "1340990", [1]),
    ("嵩", "kun", "かさ", "嵩", "かさ", "嵩", "1956520", [1]),
    ("嵩", "kun", "かさ.む", "嵩む", "かさむ", "嵩む", "1372880", [1]),
    ("嶺", "on", "レイ", "分水嶺", "ぶんすいれい", "分水嶺", "1503850", [1, 2]),
    ("嶺", "kun", "みね", "嶺", "みね", "峰", "1516250", [1]),
    ("巌", "on", "ガン", "巌壁", "がんぺき", "巌壁", "1839140", [1]),
    ("巌", "kun", "いわ", "巌", "いわ", "岩", "1217270", [1, 2]),
    ("巌", "kun", "いわお", "巌", "いわお", "巌", "2801250", [1]),
]
WHY = {
    "尭尭": "The only full pinned written family containing 尭. Untagged but unrestricted; KanjiPedia confirms mountain height and Jitsu supplies an attested classical fragment. Recognition/form guide only, not a claim of everyday frequency.",
    "峻別": "Qualifying news2 spelling, with nf42; strict-distinction sense independently checked in KanjiPedia.",
    "嵩": "Qualifying news2 spelling, with nf40; the noun directly supports かさ.",
    "嵩む": "Untagged written form with usually-kana sense flag. KanjiPedia corroborates the verb and expense collocation; the article teaches the kana tendency and inflection explicitly.",
    "分水嶺": "Qualifying news2 spelling, with nf40; selected concrete and figurative senses independently confirmed in Digital Daijisen.",
    "峰": "Reuse the existing higher-priority primary identity 峰/みね. 嶺 is an unrestricted untagged spelling in the same family; this selection concerns the mountain sense only.",
    "巌壁": "No qualifying-priority 巌 spelling in the investigated families. This unrestricted form has its own KanjiPedia entry; 岩壁, not 巌壁, carries news2/nf39. Teach their common identity without transferring priority to 巌壁 or inventing a second cliff type.",
    "岩": "Reuse the existing higher-priority primary identity 岩/いわ. 巌 is an unrestricted untagged spelling in the same family, not a new いわ article.",
    "巌": "Untagged, explicitly poetical noun いわお. KanjiPedia confirms the meaning and an attested Kimigayo fragment supplies a recognition example; 巖's outdated-form flag remains explicit.",
}
sys.path.insert(0, str(ROOT / "tools"))
import generate_strokes
from audit_n1_batch import metadata_and_hint, teachable_lexical_pair


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def record(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


def meta(name):
    return metadata_and_hint(ROOT.joinpath(*name.split("/")).read_text("utf-8"))[0]


assert git("rev-parse", "HEAD").decode().strip() == BASE
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert not OUT.exists()
source_bytes = git("show", BASE + ":docs/n1-sources/source-index.json")
source = {r["kanji"]: r for r in json.loads(source_bytes)}
manifest = json.loads(git("show", BASE + ":manifest.json"))
baseline = json.loads((F / "b207-research" / "baseline.json").read_bytes())
assert baseline["baseCommit"] == BASE
pending = [r for r in source.values() if r["statusAtFreeze"] == "pending"]
assert len(pending) == 1228
assert sum(r["article"] not in manifest["files"] for r in pending) == 168
families = {}
for path in sorted((F / "b207-research").glob("families-*.txt")):
    for block in re.split(r"^===== Complete pinned JMdict family ",
                          path.read_text("utf-8"), flags=re.M)[1:]:
        header, xml = block.split("\n", 1)
        eid, digest = re.fullmatch(r"(\d+); SHA256 ([a-f0-9]{64}) =====", header).groups()
        raw = xml.removesuffix("\n").encode()
        assert sha(raw) == digest == baseline["familySha256"][eid]
        families[eid] = ET.fromstring(raw)
assert len(families) == 121
expected = {f"kanji/{c}.md" for c in MEMBERS} | set(RETAINED)
expected |= {f"words/{row[5]}.md" for row in SELECTIONS}
changed = set(git("diff", "--name-only", "HEAD", "-z").decode().strip("\0").split("\0"))
changed |= set(git("ls-files", "--others", "--exclude-standard", "-z")
               .decode().strip("\0").split("\0"))
changed.discard("")
assert changed == expected, (changed - expected, expected - changed)
assert len(expected) == 18
selections = []
for c, kind, reading, spelling, kana, primary, eid, senses in SELECTIONS:
    name, entry = f"words/{primary}.md", families[eid]
    m = meta(name)
    assert m["word"] == primary and m["reading"] == kana
    assert all(teachable_lexical_pair(entry, spelling, kana, sense) for sense in senses)
    assert all(teachable_lexical_pair(entry, primary, kana, sense) for sense in senses)
    k = next(n for n in entry.findall("k_ele") if n.findtext("keb") == spelling)
    r = next(n for n in entry.findall("r_ele") if n.findtext("reb") == kana)
    assert not k.findall("ke_inf") and not r.findall("re_inf")
    reuse = name in manifest["files"]
    assert reuse == (primary in ("峰", "岩"))
    if not reuse:
        assert "jlpt" not in m
    selections.append({
        "kanji": c, "kind": kind, "sourceReading": reading, "spelling": spelling,
        "reading": kana, "article": name, "entryId": eid, "senseNumber": senses[0],
        "additionalSenseNumbers": senses[1:], "reuse": reuse,
        "writtenPriority": [n.text for n in k.findall("ke_pri")],
        "readingPriority": [n.text for n in r.findall("re_pri")],
        "senseFlags": {str(i): [n.text for n in entry.findall("sense")[i-1].findall("misc")]
                       for i in senses},
        "rationale": WHY[primary],
    })
cards, dispositions = {}, []
for c in MEMBERS:
    m = meta(f"kanji/{c}.md")
    frozen = source[c]["metadata"]
    assert source[c]["article"] not in manifest["files"]
    for key in ("kanji", "strokes", "radical", "radicalNumber", "onyomi", "kunyomi"):
        assert m[key] == frozen[key], (c, key)
    assert m["jlpt"] == 1 and "grade-9" in m["tags"]
    assert set(m["distractors"]).isdisjoint(m["quiz_exclusions"])
    for other in m["distractors"] + m["quiz_exclusions"]:
        assert other in MEMBERS or f"kanji/{other}.md" in manifest["files"], (c, other)
    cards[c] = {"sourceRow": source[c]["sourceRow"], "metadata": m}
    for kind, field, chosen in (("on", "onyomi", "quizOnyomi"),
                                 ("kun", "kunyomi", "quizKunyomi")):
        assert set(m[chosen]) <= set(frozen[field])
        for reading in frozen[field]:
            refs = [s for s in selections if s["kanji"] == c and s["kind"] == kind
                    and s["sourceReading"] == reading]
            assert bool(refs) == (reading in m[chosen]), (c, reading)
            dispositions.append({"kanji": c, "kind": kind, "reading": reading,
                                 "disposition": "selected" if refs else "source-only",
                                 "supportArticles": [r["article"] for r in refs]})
assert len(dispositions) == 17
assert sum(r["disposition"] == "selected" for r in dispositions) == 9
retained = {}
for name in RETAINED:
    old = git("show", BASE + ":" + name).decode().replace("\r\n", "\n")
    new = ROOT.joinpath(*name.split("/")).read_text("utf-8")
    old_m, old_h = metadata_and_hint(old)
    new_m, new_h = metadata_and_hint(new)
    assert old_m == new_m, name
    if name.startswith("words/"):
        expected_hint = {"words/岩.md": "石 at the bottom",
                         "words/峰.md": "山 on the left"}[name]
        assert old_h == []
        assert new_h == [("typing_hint", expected_hint, False)]
    else:
        assert old_h == new_h
    retained[name] = {"baseNormalizedSha256": sha(old.encode()),
                      "draftNormalizedSha256": sha(new.encode()),
                      "metadataExceptTypingHintUnchanged": True,
                      "typingHintBefore": old_h[0][1] if old_h else None,
                      "typingHintAfter": new_h[0][1] if new_h else None}

snapshot = json.loads(git("show", BASE + ":docs/n1-source-snapshot.json"))
converter = Path(generate_strokes.__file__).read_bytes().replace(b"\r\n", b"\n")
assert sha(converter) == snapshot["kanjivg"]["converter"]["normalizedSha256"]
assert generate_strokes.KANJIVG_REVISION == snapshot["kanjivg"]["revision"]
variants = json.loads((ROOT / "tools" / "order_variants.json").read_bytes())
strokes = []
for c in MEMBERS:
    svg_path = F / "b207-research" / "strokes" / f"{ord(c):05x}.svg"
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
    target.write_bytes(raw)
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    if not svg_path.exists():
        svg_path.write_bytes(svg)
    strokes.append({"kanji": c, "gitBlob": blob, "sourceSha256": sha(svg),
                    "runtimeSha256": sha(raw), "strokeCount": stroke["strokeCount"],
                    "converterNormalizedSha256": sha(converter),
                    "revision": generate_strokes.KANJIVG_REVISION})

OUT.mkdir()
for name in sorted(expected | {f"strokes/{c}.json" for c in MEMBERS}):
    target = OUT.joinpath(*name.split("/"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n"))
record(OUT / "selection.json", {
    "baseCommit": BASE, "selectionBase": BASE, "members": MEMBERS, "cards": cards,
    "selections": selections, "readingDispositions": dispositions, "retained": retained,
    "held": {
        "崚": "No written-form family in the complete pinned JMdict scan; no primary support selected.",
        "嵯": "Three captured families are archaic 嵯峨 or proper service/organization names; 峨 has no current card and is not a selected frozen addition here.",
        "巴": "Deferred only to keep this batch bounded; captured source research is not a rejection.",
        "巽": "Deferred only to keep this batch bounded; captured source research is not a rejection.",
    },
    "baselineDelivered": 1060, "baselineRemaining": 168,
    "dictionaryPin": "continuation-20261201",
    "dictionaryGzipSha256": baseline["dictionaryGzipSha256"],
    "sourceIndexGitBlobSha256": sha(source_bytes),
    "strokes": strokes,
    "status": "First installed author draft; native checks, formal reviews and publication pending.",
    "limits": [
        "Captured comparison sources are not all freshly inspected yet; no full-read claim is made for the 70-article packet.",
        "Finite native selector and Type evidence remains to be bound to these actual draft headers.",
        "No Android UI or device acceptance; existing issue 147 remains separate.",
        "Existing 峰 Word Reading ね fallback (issue 70) must be distinguished from new 嶺 selector behavior.",
    ],
})
record(OUT / "inventory.json", {
    p.relative_to(OUT).as_posix(): {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                                   "lines": len(p.read_text("utf-8").splitlines())}
    for p in sorted(OUT.rglob("*")) if p.is_file()
})
print(json.dumps({"snapshot": str(OUT), "kanji": 5, "newWords": 7, "reusedWords": 2,
                  "retainedKanji": 4, "readingRows": 17, "selected": 9, "sourceOnly": 8,
                  "strokeFiles": 5, "published": False}, ensure_ascii=False))
