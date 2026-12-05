"""Bind completed reads without rewriting the original capture records."""
import hashlib
import json
import subprocess
from pathlib import Path

from b201_content import BASE

F, ROOT = Path(__file__).parent, Path.cwd()
E = F / "b201-evidence"
prepared, out = E / "final", E / "author-checked"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
assert not out.exists()
out.mkdir()


def dump(name, data):
    (out / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8", newline="\n")


inspection = json.loads((prepared / "baseline-inspection.json").read_bytes())
assert len(inspection["files"]) == 100
assert len(inspection["pendingCompleteReads"]) == 6
assert inspection["pendingArticleParts"] == 2
assert inspection["missingCandidatePaths"] == ["kanji/膝.md", "kanji/芯.md"]
files = {row["path"]: row for row in inspection["files"] + inspection["pendingCompleteReads"]}
name = "kanji/藤.md"
raw = subprocess.check_output(["git", "show", BASE + ":" + name])
files[name] = {
    "path": name, "gitBytesSha256": hashlib.sha256(raw).hexdigest(),
    "lines": len(raw.decode("utf-8").replace("\r\n", "\n").splitlines()),
}
for name, row in files.items():
    raw = subprocess.check_output(["git", "show", BASE + ":" + name])
    assert hashlib.sha256(raw).hexdigest() == row["gitBytesSha256"], name
inspection.update(
    files=sorted(files.values(), key=lambda row: row["path"]),
    required=sorted((set(inspection["required"]) - {"kanji/膝.md", "kanji/芯.md"}) | {"kanji/藤.md"}),
    pendingCompleteReads=[], pendingArticleParts=0, missingCandidatePaths=[],
    inspectionMethod=(
        "Complete reads: 100 baseline articles in all 16 preserved parts; six additional articles "
        "in both final/articles parts; the complete exact-base 藤 card through the file-view tool. "
        "Absent 膝/芯 are not endpoints: 藤 replaces the former visual distractor, and the latter "
        "is removed from the proposed exclusions. No new constituent is introduced. "
        "Hashes bind exact source bytes, not linguistic acceptance."
    ),
)
dump("baseline-inspection.json", inspection)

selection = json.loads((prepared / "selection.json").read_bytes())
state = selection["inspection"]
known, pending = set(state["knownCompleteFamiliesRead"]), set(state["pendingEntryIds"])
assert len(known) == 174 and pending == {"1322490", "1322540"}
assert state["pendingFamilyParts"] == 1
packet = (prepared / "families.xml").read_bytes()
assert hashlib.sha256(packet).hexdigest() == selection["packetSha256"]
state.update(
    knownCompleteFamiliesRead=sorted(known | pending), pendingEntryIds=[], pendingFamilyParts=0,
    completeFamiliesRead=len(selection["entryIds"]),
    completeAuthorFamiliesInspectedAcrossPackets=len(known | pending),
    method=(
        "All 135 initial candidate families and all 39 additional baseline families read completely. "
        "Both pending families in final/families-01.txt read completely; the eight selected new-word "
        "families were additionally inspected as full XML. Final packet families are a subset of "
        "these complete reads. Sense restrictions, flags and lexical identity remain distinct from "
        "priority status; hashes do not establish comprehension."
    ),
    limits="Author source inspection only; independent linguistic and integration review pending.",
)
selection["limits"] = "Source-backed draft; independent review and rendered-tree verification pending."
original = E / "candidate-selection.json"
assert json.loads(original.read_bytes())["batch"] == "199"
selection["captureLabelClarification"] = {
    "originalCapture": "candidate-selection.json",
    "originalSha256": hashlib.sha256(original.read_bytes()).hexdigest(),
    "capturedLabel": "199", "actualBatch": "201",
    "explanation": (
        "The inherited capture adapter updated its paths and base but retained the standalone batch label. "
        "The original source capture remains unchanged; this derived, inspected selection identifies B201."
    ),
}
(out / "families.xml").write_bytes(packet)
dump("selection.json", selection)

observations = {
    "高騰": (26, None, "Sharp rise, especially prices. The headed price example is verified; not an unrestricted only-prices rule."),
    "沸騰": (38, None, "Boiling, heated public activity and soaring share prices are distinct attested senses. Only the headed first two dictionary blocks and the initial encyclopedia portion were read."),
    "骨髄": (38, None, "Physical marrow and depths of the heart; an older essential-point use also appears. JMdict's obsolete flag is sense-local, not a ban on all figurative uses."),
    "真髄": (27, None, "The actual heading is 神髄/真髄 with しんずい. The earlier failed bare alias is separately preserved, not reclassified as a successful fetch."),
    "魂": (42, None, "The Digital Daijisen multi-heading block distinguishes soul, vitality, valuable things and suffix use; the beginning of Seisenban was also read. No empirical claim about souls."),
    "霊魂": (37, None, "Soul/spirit as a belief concept, not necessarily an evil ghost or a dead person's soul. First two dictionary blocks and beginning of encyclopedia read."),
    "麗しい": (25, None, "Appearance, voice or bearing and admirable relationships. Absence of a priority tag is not evidence of blanket rarity."),
    "麗らか": (28, None, "Fine bright weather and cheerful qualities; ordinary kana usage is separately supported by JMdict."),
    "麻": (52, None, "Hemp plus broader fibre/material uses, including leaf-derived fibres. A textile 麻 label does not uniquely identify the plant; no old plant taxonomy is adopted."),
    "麻酔": (26, None, "General and local anesthesia, and noun patterns including 麻酔をかける. Historical sleep/enthrallment meanings have spelling restrictions; not imported as unrestricted modern medical senses."),
}
complete = {"高騰", "真髄", "麗しい", "麗らか"}
word_entries = []
for form, (last, _, observation) in observations.items():
    folder = E / "usage"
    receipt = json.loads((folder / f"{form}-receipt.json").read_bytes())
    raw, text = (folder / f"{form}.html").read_bytes(), (folder / f"{form}-inspection.txt").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == receipt["sha256"]
    lines = len(text.decode("utf-8").splitlines())
    assert last <= lines
    if form in complete:
        assert last == lines, (form, last, lines)
    word_entries.append({
        "form": form, "dictionary": "Kotobank headed dictionary entries", "url": receipt["url"],
        "requestedUrl": receipt["requestedUrl"], "retrievedAt": receipt["retrievedAt"],
        "responseSha256": receipt["sha256"], "responseBytes": receipt["bytes"],
        "inspectionTextSha256": hashlib.sha256(text).hexdigest(),
        "inspection": {
            "artifact": f"usage/{form}-inspection.txt", "linesRead": [1, last],
            "totalArtifactLines": lines, "completePreparedTextRead": form in complete,
            "completeRawPageRead": False,
        },
        "observation": observation, "rawPagePublished": False,
    })
for form, observation in (
    ("騰がる", "Actual headed あ-がる entry: momentum/prices rising, with a horse-jumping historical note. This supports the real spelling boundary, independently of the frozen あが.る label."),
    ("騰る", "Actual headed のぼ-る entry: jumping/rising vigorously or going high. It is not a family-wide alias permission for ordinary 上る/登る/昇る."),
):
    folder = E / "linked-words"
    receipt = json.loads((folder / f"{form}-receipt.json").read_bytes())
    raw = (folder / f"{form}.html").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == receipt["sha256"]
    word_entries.append({
        **{key: receipt[key] for key in ("form", "url", "requestedUrl", "retrievedAt")},
        "dictionary": "Kanjipedia word entry", "responseSha256": receipt["sha256"],
        "responseBytes": receipt["bytes"],
        "inspection": "HTML lines 50-115 read, covering the complete headed word, reading and definition; not a claim to have read every site/navigation element.",
        "observation": observation, "rawPagePublished": False,
    })
dump("word-source-inspection.json", word_entries)
dump("rulings.json", [
    "Last five Joyo rows form one batch; no name-use or absent constituent is added.",
    "Eight new words and three stable-identity reuses. New words get no inferred JLPT level.",
    "上がる receives a narrow rare price-writing note; its other senses are not transferred to 騰がる.",
    "御魂 supplies 魂/たま in the existing 御霊 article, limited to the applicable first sense. The Christian sense remains 御霊 only.",
    "The kana-primary きれい identity, N5 level and empty kanji array remain unchanged. Only the available 麗 constituent is a required alias mapping; absent 綺 is explicitly accounted for, not silently omitted from a new word's header.",
    "麗しい and 麗らか are verified recognition words without qualifying spelling tags; lack of tags is not a rarity judgment.",
    "麻婆/spec2 is eligible evidence, not a missing candidate. The long loanword-related マア reading is recognition-only by this bounded teaching selection.",
    "Raw proprietary captures and historical glyph images stay private. Public records use paraphrases, short citations and hashes.",
    "The original source capture's inherited batch label is preserved and clarified; a successful capture is distinct from a completed read.",
])
print(json.dumps({
    "baselineArticlesRead": len(files), "completeAuthorFamiliesRead": len(known | pending),
    "selectedCompleteFamilies": len(selection["entryIds"]),
    "lexicalSourceInspections": len(word_entries), "publication": False,
}, ensure_ascii=False))
