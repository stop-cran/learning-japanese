"""Seal the bounded B207 revision after the actual word-reading witness."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
OLD, OUT = F / "b207-draft-v1", F / "b207-draft-v2"
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import metadata_and_hint

sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


assert not OUT.exists()
selection = json.loads((OLD / "selection.json").read_bytes())
baseline = selection["baseCommit"]
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == baseline
witness = F / "b207-native-words-v2" / "reading-author-v1"
report = json.loads((witness / "report.json").read_bytes())
assert report["exitCode"] == 1
stdout = (witness / "stdout.tsv").read_bytes()
text = stdout.decode("utf-8")
assert "reading\t巌\tSmall+holder+岩\t64\t64\t4\t" in text
assert sha(stdout) == report["stdoutSha256"]
selection["selections"] = [r for r in selection["selections"] if r["article"] != "words/巌.md"]
assert len(selection["selections"]) == 8 and not (ROOT / "words" / "巌.md").exists()
for row in selection["readingDispositions"]:
    if row["kanji"] == "巌" and row["reading"] == "いわお":
        row.update(disposition="source-only", supportArticles=[])
        row["reason"] = "Lexically valid poetic noun, but its new whole-word reading question offers the equally attested いわ as wrong in all 64 stocked holder-pool draws. Preserve the reading and attested fragment in the kanji reference; defer the word article and selected practice key rather than publish that known ambiguity."
for c, row in selection["cards"].items():
    row["metadata"] = metadata_and_hint((ROOT / "kanji" / f"{c}.md").read_text("utf-8"))[0]
for name, row in selection["retained"].items():
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    row["draftNormalizedSha256"] = sha(raw)
names = set(json.loads((OLD / "inventory.json").read_bytes())) - {"selection.json", "words/巌.md"}
assert len(names) == 22
OUT.mkdir()
for name in sorted(names):
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    destination = OUT.joinpath(*name.split("/"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(raw)
selection["authorRevision"] = {
    "originalSelectionSha256": sha((OLD / "selection.json").read_bytes()),
    "nativeWitnessReportSha256": sha((witness / "report.json").read_bytes()),
    "deferredNewArticle": "words/巌.md",
    "retainedOriginalDraft": "b207-draft-v1/words/巌.md",
    "witness": "巌/いわお with 岩/いわ, 猫, 犬: valid いわ offered as wrong in 64/64 four-choice draws.",
    "resolution": "Remove only the unpublished poetic word and its selected kun key. All five kanji remain; 巌 has 巌壁/ガン and retained 岩/いわ support.",
    "separateDiagnostic": "Retained 峰/みね exposes attested ね in 142/384 checked draws, including two forced holder pools. Existing issue70, not introduced by this draft; not called a clean baseline reading result.",
}
selection["status"] = "Revised installed author draft; six new words, two retained words, eight selected raw readings and nine source-only rows. Formal reviews and publication pending."
save(OUT / "selection.json", selection)
save(OUT / "inventory.json", {
    p.relative_to(OUT).as_posix(): {"sha256": sha(p.read_bytes()),
                                  "bytes": p.stat().st_size,
                                  "lines": len(p.read_text("utf-8").splitlines())}
    for p in sorted(OUT.rglob("*")) if p.is_file()
})
cases = json.loads((F / "b207-word-cases.json").read_bytes())
cases["directGuards"].pop("巌")
cases["directGuards"]["巌壁"].remove("巌")
cases["uniquePairCount"] = len({
    tuple(sorted((a, b))) for a, others in cases["directGuards"].items() for b in others
})
assert cases["uniquePairCount"] == 21
cases["draftSelectionSha256"] = sha((OUT / "selection.json").read_bytes())
save(F / "b207-word-cases-v2.json", cases)
harness = (F / "b207_native_words_v2.kt").read_text("utf-8")
line = '        "巌" to ("いわお" to setOf("いわお", "いわ")),\n'
assert harness.count(line) == 1
harness = harness.replace(line, "").replace(', "巌")', ")")
harness = harness.replace("all.size == 5819", "all.size == 5818")
harness = harness.replace("pairs.size == 24", "pairs.size == 21")
runner = (F / "b207_native_words_v2.py").read_text("utf-8")
runner = runner.replace('"b207-native-words-v2"', '"b207-native-words-v3"')
runner = runner.replace('"b207-word-cases.json"', '"b207-word-cases-v2.json"')
runner = runner.replace('"b207_native_words_v2.kt"', '"b207_native_words_v3.kt"')
runner = runner.replace('== cases["uniquePairCount"] == 24', '== cases["uniquePairCount"] == 21')
runner = runner.replace("== 5819", "== 5818").replace("only seven new words'", "only six new words'")
runner = runner.replace(
    "The new 巌 word protects both source-verified いわお and いわ.",
    "The unsafe unpublished 巌/いわお word has been removed after the preserved v2 witness; its reading is source-only on the kanji card.")
for name, content in (("b207_native_words_v3.kt", harness),
                      ("b207_native_words_v3.py", runner)):
    path = F / name
    assert not path.exists()
    path.write_text(content, "utf-8", newline="\n")
print(json.dumps({"snapshot": str(OUT), "kanji": 5, "newWords": 6,
                  "reusedWords": 2, "selected": 8, "sourceOnly": 9,
                  "literalWordPairs": 21}, ensure_ascii=False))
