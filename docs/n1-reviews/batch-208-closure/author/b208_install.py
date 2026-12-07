"""Bind the installed B208 author draft to frozen metadata and pinned sources."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "b92566a40be1f223926e4826bd22bdc2ac0b3c2a"
OUT = F / "b208-draft-v1"
MEMBERS = list("巴巽庄弘彦彬")
RETAINED = [f"kanji/{c}.md" for c in "位屋広報山文質"]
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


def text(name):
    return ROOT.joinpath(*name.split("/")).read_text("utf-8")


assert git("rev-parse", "HEAD").decode().strip() == BASE
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert not OUT.exists()
decisions = json.loads((F / "b208-research-decisions.json").read_bytes())
assert decisions["baseCommit"] == decisions["selectionBase"] == BASE
assert [r["kanji"] for r in decisions["members"]] == MEMBERS
source_bytes = git("show", BASE + ":docs/n1-sources/source-index.json")
source = {r["kanji"]: r for r in json.loads(source_bytes)}
manifest = json.loads(git("show", BASE + ":manifest.json"))
baseline = json.loads((F / "b208-research" / "baseline.json").read_bytes())
assert baseline["baseCommit"] == BASE
pending = [r for r in source.values() if r["statusAtFreeze"] == "pending"]
assert len(pending) == 1228
assert sum(r["article"] not in manifest["files"] for r in pending) == 163
families = {}
for path in sorted((F / "b208-research").glob("families-*.txt")):
    for block in re.split(r"^===== Complete pinned JMdict family ",
                          path.read_text("utf-8"), flags=re.M)[1:]:
        header, xml = block.split("\n", 1)
        eid, digest = re.fullmatch(r"(\d+); SHA256 ([a-f0-9]{64}) =====", header).groups()
        raw = xml.removesuffix("\n").encode()
        assert sha(raw) == digest == baseline["familySha256"][eid]
        families[eid] = ET.fromstring(raw)
assert len(families) == 101
expected = {f"kanji/{c}.md" for c in MEMBERS} | set(RETAINED)
expected |= {r["article"] for r in decisions["members"]}
changed = set(git("diff", "--name-only", "HEAD", "-z").decode().strip("\0").split("\0"))
changed |= set(git("ls-files", "--others", "--exclude-standard", "-z")
               .decode().strip("\0").split("\0"))
changed.discard("")
assert changed == expected, (changed - expected, expected - changed)
assert len(expected) == 19

selections, hints = [], {}
for row in decisions["members"]:
    c, name, eid = row["kanji"], row["article"], row["entryId"]
    spelling = row.get("supportSpelling", row["word"])
    kana, primary, senses = row["reading"], row["word"], row["selectedSenses"]
    entry = families[eid]
    m, hint = metadata_and_hint(text(name))
    assert m["word"] == primary and m["reading"] == kana
    assert name not in manifest["files"] and "jlpt" not in m
    assert all(teachable_lexical_pair(entry, spelling, kana, s) for s in senses)
    assert all(teachable_lexical_pair(entry, primary, kana, s) for s in senses)
    k = next(n for n in entry.findall("k_ele") if n.findtext("keb") == spelling)
    r = next(n for n in entry.findall("r_ele") if n.findtext("reb") == kana)
    assert not k.findall("ke_inf") and not r.findall("re_inf")
    assert c in spelling
    assert f"[{c}](../kanji/{c}.md)" in text(name)
    kind = "on" if row["quizOnyomi"] else "kun"
    chosen = row["quizOnyomi"] or row["quizKunyomi"]
    assert len(chosen) == 1
    assert row["sourceRow"] == source[c]["sourceRow"]
    selections.append({
        "kanji": c, "kind": kind, "sourceReading": chosen[0],
        "spelling": spelling, "reading": kana, "article": name,
        "entryId": eid, "senseNumber": senses[0],
        "additionalSenseNumbers": senses[1:], "reuse": False,
        "writtenPriority": [n.text for n in k.findall("ke_pri")],
        "primaryWrittenPriority": row["writtenPriority"],
        "readingPriority": [n.text for n in r.findall("re_pri")],
        "senseFlags": {str(i): [n.text for n in entry.findall("sense")[i-1].findall("misc")]
                       for i in senses},
        "rationale": row.get("untaggedJustification",
                             "Qualifying spelling priority and exact unrestricted lexical pair."),
    })
    hints[name] = hint

cards, dispositions = {}, []
for row in decisions["members"]:
    c = row["kanji"]
    m = metadata_and_hint(text(f"kanji/{c}.md"))[0]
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
        assert m[chosen] == row[chosen]
        assert set(m[chosen]) <= set(frozen[field])
        for reading in frozen[field]:
            refs = [s for s in selections if s["kanji"] == c and s["kind"] == kind
                    and s["sourceReading"] == reading]
            assert bool(refs) == (reading in m[chosen]), (c, reading)
            dispositions.append({
                "kanji": c, "kind": kind, "reading": reading,
                "disposition": "selected" if refs else "source-only",
                "supportArticles": [r["article"] for r in refs],
                "sourceOnlyRationale": row["sourceOnly"].get(reading),
            })
assert len(dispositions) == 18
assert sum(r["disposition"] == "selected" for r in dispositions) == 6
retained = {}
for name in RETAINED:
    old = git("show", BASE + ":" + name).decode().replace("\r\n", "\n")
    new = text(name)
    assert metadata_and_hint(old) == metadata_and_hint(new), name
    retained[name] = {
        "baseNormalizedSha256": sha(old.encode()),
        "draftNormalizedSha256": sha(new.encode()),
        "metadataUnchanged": True,
    }

snapshot = json.loads(git("show", BASE + ":docs/n1-source-snapshot.json"))
converter = Path(generate_strokes.__file__).read_bytes().replace(b"\r\n", b"\n")
assert sha(converter) == snapshot["kanjivg"]["converter"]["normalizedSha256"]
assert generate_strokes.KANJIVG_REVISION == snapshot["kanjivg"]["revision"]
variants = json.loads((ROOT / "tools" / "order_variants.json").read_bytes())
strokes = []
for c in MEMBERS:
    svg_path = F / "b208-research" / "strokes" / f"{ord(c):05x}.svg"
    svg = svg_path.read_bytes() if svg_path.exists() else generate_strokes.fetch_svg(c).encode()
    inventory = source[c]["kanjivgInventory"]
    blob = hashlib.sha1(f"blob {len(svg)}\0".encode() + svg).hexdigest()
    assert len(svg) == inventory["size"] and blob == inventory["sha"]
    stroke = generate_strokes.convert(c, svg.decode())
    if c in variants:
        stroke["orderVariants"] = variants[c]
    assert stroke["strokeCount"] == len(stroke["strokes"]) == source[c]["metadata"]["strokes"]
    assert all(len(r["points"]) == generate_strokes.POINTS_PER_STROKE for r in stroke["strokes"])
    raw = (json.dumps(stroke, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
    target = ROOT / "strokes" / f"{c}.json"
    assert not target.exists()
    target.write_bytes(raw)
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    if not svg_path.exists():
        svg_path.write_bytes(svg)
    strokes.append({
        "kanji": c, "gitBlob": blob, "sourceSha256": sha(svg),
        "runtimeSha256": sha(raw), "strokeCount": stroke["strokeCount"],
        "converterNormalizedSha256": sha(converter),
        "revision": generate_strokes.KANJIVG_REVISION,
    })

OUT.mkdir()
for name in sorted(expected | {f"strokes/{c}.json" for c in MEMBERS}):
    target = OUT.joinpath(*name.split("/"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n"))
record(OUT / "selection.json", {
    "baseCommit": BASE, "selectionBase": BASE, "members": MEMBERS, "cards": cards,
    "selections": selections, "readingDispositions": dispositions, "retained": retained,
    "typingHints": hints, "held": decisions["deferred"],
    "baselineDelivered": 1065, "baselineRemaining": 163,
    "dictionaryPin": "continuation-20261201",
    "dictionaryGzipSha256": baseline["dictionaryGzipSha256"],
    "sourceIndexGitBlobSha256": sha(source_bytes), "strokes": strokes,
    "status": "First installed author draft; native checks, formal reviews and publication pending.",
    "limits": [
        "The 93-article context packet, 24 supplementary articles, and their 38 complete families have been read by the author; these are not independent reviews.",
        "Finite native selector and Type evidence remains to be bound to these actual draft headers.",
        "No Android UI, phone or font acceptance; issue 147 remains separate.",
        "Type hints request one spelling without changing accepted spellings, identity or grading.",
    ],
})
record(OUT / "inventory.json", {
    p.relative_to(OUT).as_posix(): {
        "sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
        "lines": len(p.read_text("utf-8").splitlines()),
    }
    for p in sorted(OUT.rglob("*")) if p.is_file()
})
print(json.dumps({
    "snapshot": str(OUT), "kanji": 6, "newWords": 6, "retainedKanji": 7,
    "readingRows": 18, "selected": 6, "sourceOnly": 12,
    "strokeFiles": 6, "published": False,
}, ensure_ascii=False))
