"""Reproduce the exact baseline and retain every B203 raw diagnostic."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

F = Path(__file__).parent
source = (F / "b202_author_diagnostics.py").read_text("utf-8")
source = source[:source.index('alias = "kanji/亘.md:')]
source = source.replace("b202", "b203").replace("batch-202", "batch-203")
exec(compile(source, str(F / "b203-baseline-diagnostic-replay.py"), "exec"))

expected_errors = []
for c in members:
    expected_errors += [
        f"kanji/{c}.md: unknown keys ['phonetic']",
        f"kanji/{c}.md: tags ['jlpt-n1', 'grade-9', 'phonetic-compound'], expected prefix ['jlpt-n1', 'grade-9', 'structure-unclassified']",
    ]
alias = "kanji/伍.md: ゴ example 五 does not declare 伍 in kanji:"
assert new_errors == Counter(expected_errors)
assert new_warnings == Counter({alias: 1})
assert len(reports["baseline"]["errors"]) == 3
contract_path = root / ".github/instructions/content-structure.instructions.md"
contract = contract_path.read_text("utf-8")
assert "optional `phonetic`" in contract and "`phonetic-compound`" in contract
checker_path = root / "docs/n1-handoffs/2026-11-25/code/lean/n1_batch_tool.py"
checker = checker_path.read_text("utf-8")
assert "phonetic" not in lint.KANJI_KEYS
for name in sorted(reused):
    old_meta = n1lib.parse(old_texts[name])[0]
    new_meta = n1lib.parse(root.joinpath(*name.split("/")).read_text("utf-8"))[0]
    if name == "words/五.md":
        assert new_meta.pop("quiz_exclusions") == ["五つ"]
    assert old_meta == new_meta, name

context_path = files / "b203-context-families" / "families.xml"
context_selection = json.loads((context_path.parent / "selection.json").read_bytes())
assert sha(context_path.read_bytes()) == context_selection["xmlSha256"]
context = {e.findtext("ent_seq"): e for e in ET.fromstring(context_path.read_bytes())}
assert set(context) == {"1197870", "2845155"}
assert context["1197870"].findtext("k_ele/keb") == "雅楽"
assert context["1197870"].findtext("r_ele/reb") == "ががく"
assert context["2845155"].findtext("k_ele/keb") == "伊賀"
assert context["2845155"].findtext("r_ele/reb") == "いが"
assert context["2845155"].findtext("sense/misc") == "historical term"
signals = []
for line in (raw_dir / "meta_scan.txt").read_text("utf-8").splitlines():
    match = re.match(r"\s*(.+\.md):(\d+): (.+)", line)
    if not match:
        continue
    filename, number, detail = match.groups()
    name = "kanji/" + filename
    text = root.joinpath(*name.split("/")).read_text("utf-8")
    actual_line = text.splitlines()[int(number) - 1]
    if name in old_texts and actual_line in old_texts[name].splitlines():
        disposition = "unchanged-baseline-line"
    elif name == "kanji/察.md" and detail in (
        "亮察 1614990 not listed", "諒察 1614990 not listed", "了察 1614990 not listed"
    ):
        assert re.search(r"\[JMdict\].+entries 1214900, 1298740, 1252390, 1614990\.", text)
        assert all(form in {k[0] for k in dictionary["entries"]["1614990"]["k"]}
                   for form in ("亮察", "諒察", "了察"))
        disposition = "declared-family-in-retained-Sources-footer-not-the-scanners-first-Metadata-line"
    elif name == "kanji/伊.md" and detail == "伊賀 2845155 not listed":
        assert "https://www.weblio.jp/content/伊" in text
        disposition = "explicit-Daijisen-I-abbreviation-reference-plus-complete-pinned-historical-Iga-context-family"
    elif name == "kanji/伶.md" and detail == "雅楽 1197870 not listed":
        assert "https://kotobank.jp/word/伶人-151280" in text
        assert "https://d-museum.kokugakuin.ac.jp/bts/detail/?id=3893" in text
        disposition = "role-reference-plus-complete-pinned-gagaku-context-family-no-new-reading-selection"
    elif name == "kanji/藍.md" and detail == "褒章 1518020 not listed part of 藍綬褒章":
        unchanged = "藍綬褒章 (らんじゅほうしょう) is the Medal with Blue Ribbon."
        assert unchanged in actual_line and unchanged in old_texts[name]
        disposition = "substring-of-unchanged-baseline-clause-inside-an-edited-line"
    else:
        raise AssertionError(("Unreconciled metadata signal", line))
    signals.append({"raw": line, "sourceLine": actual_line, "disposition": disposition})
assert len(signals) == 27

quiz_warnings = [line for line in (raw_dir / "quiz_safety.txt").read_text("utf-8").splitlines()
                if line.startswith("WARN  ")]
assert len(quiz_warnings) == 9
assert all("is not mentioned in Notes" in line for line in quiz_warnings)
notes = []
for line in quiz_warnings:
    match = re.fullmatch(r"WARN  (.) \(.+\): exclusion (.) is not mentioned in Notes", line)
    assert match, line
    c, other = match.groups()
    assert other in current_k[c][0]["quiz_exclusions"]
    if (c, other) == ("伊", "彼"):
        assert "[彼]" in current_k[c][1].split("## Readings", 1)[1].split("## Common words", 1)[0]
        reason = "The comparison appears explicitly in Readings, not Notes."
    else:
        reason = "Conservative direct meaning guard; the complete exclusion list need not be repeated as a learner-facing Notes catalogue. Source/meaning review remains separate."
    notes.append({"raw": line, "targetLabel": current_k[c][0]["title"],
                  "excludedLabel": current_k[other][0]["title"], "disposition": reason})

reading_dir = files / "b203-native-reading"
red_path, green_path = (reading_dir / label / "report.json"
                        for label in ("initial-red", "curated-green"))
red, green = (json.loads(path.read_bytes()) for path in (red_path, green_path))
assert red["exitCode"] == 1 and green["exitCode"] == 0
assert red["compiledJarSha256"] == green["compiledJarSha256"]
assert red["compiledSourceSha256"] == green["compiledSourceSha256"]
assert set(red["allKanjiHashes"]) == set(green["allKanjiHashes"])
assert [name for name in red["allKanjiHashes"]
        if red["allKanjiHashes"][name] != green["allKanjiHashes"][name]] == ["kanji/伍.md"]
assert (reading_dir / "initial-red/stdout.tsv").read_text("utf-8").splitlines()[-1] == "result\t2033\t118\t23\t1472\t19"
assert (reading_dir / "curated-green/stdout.tsv").read_text("utf-8").splitlines()[-1] == "result\t2033\t118\t23\t1472\t0"
assert green["contentVersion"] == "7d8b2fc06b7b797a"
current_green_path = reading_dir / run_label / "report.json"
current_green = json.loads(current_green_path.read_bytes())
assert current_green["exitCode"] == 0
assert current_green["contentVersion"] == json.loads((root / "manifest.json").read_bytes())["contentVersion"]
assert current_green["compiledSourceSha256"] == green["compiledSourceSha256"]
assert current_green["compiledJarSha256"] == green["compiledJarSha256"]
assert set(current_green["allKanjiHashes"]) == set(green["allKanjiHashes"])
assert sorted(name for name in green["allKanjiHashes"]
              if green["allKanjiHashes"][name] != current_green["allKanjiHashes"][name]) == [
                  "kanji/亮.md", "kanji/伍.md", "kanji/伽.md"]
current_stdout = (reading_dir / run_label / "stdout.tsv").read_bytes()
assert sha(current_stdout) == current_green["stdoutSha256"]
assert current_stdout.decode("utf-8").splitlines()[-1] == "result\t2033\t118\t23\t1472\t0"

assert current_k["伍"][0]["distractors"] == ["休", "何", "供"]
assert current_k["伍"][0]["onyomi"] == ["ゴ"] and current_k["伍"][0]["kunyomi"] == ["いつつ"]
assert all("starter" in current_k[c][0]["tags"] for c in ("休", "何", "供"))
exposure = (raw_dir / "reading_exposure.txt").read_text("utf-8")
assert "0 one-holder padded hit(s)" in exposure
assert "0 production hit(s)" in exposure
record = {
    "baseCommit": base, "contentVersion": current_green["contentVersion"],
    "reusedBindings": bindings, "baselineReproduction": reports,
    "lintReconciliation": {
        "rawErrors": len(reports["current"]["errors"]), "rawWarnings": len(reports["current"]["warnings"]),
        "reproducedBaselineErrors": len(reports["baseline"]["errors"]),
        "reproducedBaselineWarnings": len(reports["baseline"]["warnings"]),
        "newContractMismatches": expected_errors,
        "contractEvidence": {
            "path": str(contract_path.relative_to(root)).replace("\\", "/"),
            "sha256": sha(contract_path.read_bytes()),
            "rule": "Optional verified phonetic fields and established phonetic-compound structure tags are permitted; structure-unclassified is for unestablished formation.",
            "legacyCheckerSha256": sha(checker_path.read_bytes()),
            "sourceEvidence": "The five actual Kanjipedia formation sections, per-entry URLs and cache hashes are bound by sources.characterEntries in the batch ledger; reviewer linguistic confirmation remains required.",
        },
        "newAliasWarning": alias,
        "aliasDisposition": "五 is the stable canonical word identity. Its complete family1268060 includes unflagged伍 with the same unrestrictedゴ reading and sense1; the article explicitly explains the formal alias. audit_n1_batch independently verifies that mapping. Do not invent伍 in canonical五 metadata.",
    },
    "metadataSignals": signals, "metadataCounts": dict(Counter(r["disposition"] for r in signals)),
    "additionalContextFamilies": {
        "entries": ["1197870", "2845155"], "record": context_selection,
        "inspected": True,
        "scope": "Two complete families read after the primary84-family packet; contextual corroboration only, not additional support mappings.",
    },
    "quizSafetyWarnings": notes,
    "readingReconciliation": {
        "literalForbiddenKeys": ["い", "いつ"], "target": "伍",
        "redReportSha256": sha(red_path.read_bytes()), "greenReportSha256": sha(green_path.read_bytes()),
        "redHits": 19, "greenHits": 0, "drawsEach": 1472, "poolsEach": 23,
        "cause": "The selector excludes only the target's raw on/kun readings and their mutations, not every JMdict family alternative. None of the initial仕仁伝 choices exists in Starter, leaving all three wrong slots to fallback.",
        "change": "休何供 all exist in Starter and provide distinct nonexcluded on keys. Their three curated slots fill before fallback in the tested full/Starter/one-holder pools. Raw readings, selectedゴ and the primary lexical family are unchanged.",
        "sourceBoundary": "JMdict1268060 listsご/いつ/い without reading restrictions. The two alternatives are conservatively protected, not promoted as productive standalone伍 readings.",
        "limits": "Pinned actual selector/FrontMatter on JVM with disclosed replay stand-ins; no Android UI/phone run and no guarantee for arbitrary small pools lacking the three curated cards.",
    },
    "rawHashes": {name: sha((raw_dir / name).read_bytes())
                  for name in ("lint.txt", "meta_scan.txt", "quiz_safety.txt", "reading_exposure.txt",
                               "reading_options.txt", "word_quiz.txt", "budget.txt", "grammar.txt")},
    "adapterCorrection": "The first diagnostic run stopped at the 褒章 substring on an edited 藍 line. Its whole sentence is byte-unchanged from the accepted base, while neighboring 伽藍 navigation/reading text changed. The prior script is preserved as b203-author-diagnostics-before-blue-line-disposition.py. This narrow clause check does not reapprove inherited claims or alter the raw scanner output.",
    "limits": "Raw13-error lint output is retained, not relabeled green. Three inherited errors and19 inherited warnings are reproduced. Semantic label inspection, render inspection and independent review remain separate.",
}
record["readingReconciliation"]["currentConfirmation"] = {
    "reportSha256": sha(current_green_path.read_bytes()),
    "contentVersion": current_green["contentVersion"],
    "stdoutSha256": sha(current_stdout),
    "draws": 1472, "pools": 23, "hits": 0,
    "scope": "A fresh execution on the current draft. The original isolated RED/GREEN remains unchanged; only the three stated kanji blobs changed afterward.",
}
out = files / f"b203-{run_label}-diagnostics.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "rawLintErrors": 13, "inheritedErrors": 3, "newLegacyContractMismatches": 10,
    "inheritedWarnings": 19, "newAliasWarnings": 1,
    "metadataSignals": len(signals), "metadataDispositions": record["metadataCounts"],
    "notesLocationWarnings": len(notes), "nativeReadingRedHits": 19, "nativeReadingGreenHits": 0,
}, ensure_ascii=False))
