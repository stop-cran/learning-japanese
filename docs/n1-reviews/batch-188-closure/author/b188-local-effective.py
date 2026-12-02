"""Compare retained lint against exact base blobs and verify bounded draft evidence."""
import hashlib
import io
import json
import re
import subprocess
import tarfile
from pathlib import Path
import n1lib
import n1_batch_tool as lint
import reading_exposure as exposure
import reading_options as ro

root = Path.cwd()
files = Path(__file__).parent
ledger = json.loads((root / "docs/n1-sources/batch-188-progress.json").read_bytes())
base = ledger["baseCommit"]
kc, wc = n1lib.load_cards()
index = {r["kanji"]: r for r in json.loads((root / "docs/n1-sources/source-index.json").read_bytes())}
titles = {}
for ch, (fm, _) in kc.items():
    title = fm["title"].strip().lower()
    assert title not in titles, (title, ch, titles.get(title))
    titles[title] = ch
jm = n1lib.build_jmdict_cache()
report = lint.Report()
for ch in ledger["membership"]:
    lint.lint_kanji(report, ch, index, kc, wc, titles, jm)
new_words = sorted({row["article"][6:-3] for row in ledger["supportMappings"] if row["newArticle"]})
for word in new_words:
    lint.lint_word(report, word, kc, wc, jm)

import sys
import xml.etree.ElementTree as ET
sys.path.insert(0, str(root / "tools"))
from audit_n1_batch import support_spelling, teachable_lexical_pair
expected_aliases = {
    "胆": ("肝", "胆", "きも"),
    "脅": ("おどかす", "脅かす", "おど.かす"),
    "脚": ("足", "脚", "あし"),
}
expected_warnings = {
    f"kanji/{ch}.md: {raw} example {word} does not declare {ch} in kanji:"
    for ch, (word, spelling, raw) in expected_aliases.items()
}
assert not report.errors and set(report.warnings) == expected_warnings, (report.errors, report.warnings)
families = {entry.findtext("ent_seq"): entry for entry in
            ET.parse(root / "docs/n1-sources/batch-188-jmdict.xml").getroot()}
verified_aliases = []
for ch, (word, spelling, raw) in expected_aliases.items():
    matches = [row for row in ledger["supportMappings"]
               if row["kanji"] == ch and row["article"] == f"words/{word}.md"]
    assert len(matches) == 1
    row = matches[0]
    fm, text = wc[word]
    assert ch not in fm["kanji"] and row["spelling"] == spelling
    entries = [families[eid] for eid in row["entryIds"]]
    assert support_spelling(row, fm, text, ch, entries) == spelling
    assert all(any(teachable_lexical_pair(entry, spelling, fm["reading"], sense)
                   for entry in entries) for sense in row["senseNumbers"])
    assert any(decision["kanji"] == ch and decision["reading"] == raw
               and decision["selected"] and decision["article"] == row["article"]
               for decision in ledger["readingDispositions"])
    assert f"(../kanji/{ch}.md)" in text
    assert f"(../words/{word}.md)" in kc[ch][1]
    verified_aliases.append({
        "kanji": ch, "word": word, "spelling": spelling,
        "entryIds": row["entryIds"], "senseNumbers": row["senseNumbers"],
        "primaryKanjiArrayPreserved": fm["kanji"],
        "reason": "The legacy lint only checks the primary array; the current auditor accepts explicit source-verified alternate mappings."
    })


base_k, base_w = {}, {}
data = subprocess.check_output(["git", "-c", "core.longpaths=true", "archive", base, "kanji", "words"])
with tarfile.open(fileobj=io.BytesIO(data)) as archive:
    for member in archive:
        if member.isfile() and member.name.endswith(".md"):
            target = base_k if member.name.startswith("kanji/") else base_w
            target[Path(member.name).stem] = n1lib.parse(archive.extractfile(member).read().decode("utf-8").replace("\r\n", "\n"))
reused_k = list(dict.fromkeys(r["article"][6:-3] for r in ledger["changedReusedPassages"] if r["article"].startswith("kanji/")))
reused_w = {r["article"][6:-3] for r in ledger["changedReusedPassages"] if r["article"].startswith("words/")}
affected = set(ledger["membership"]) | set(reused_k)
reused_w.update(w for w, (fm, _) in base_w.items() if affected & set(fm.get("kanji", [])))
baseline_reports = {}
for label, ks, ws in [("base", base_k, base_w), ("draft", kc, wc)]:
    current = lint.Report()
    label_titles = {fm["title"].strip().lower(): ch for ch, (fm, _) in ks.items()}
    for ch in reused_k:
        lint.lint_kanji(current, ch, index, ks, ws, label_titles, jm, strict=False)
    for word in sorted(reused_w):
        lint.lint_word(current, word, ks, ws, jm, strict=False)
    baseline_reports[label] = {"errors": sorted(current.errors), "warnings": sorted(current.warnings)}
assert baseline_reports["base"]["errors"] == baseline_reports["draft"]["errors"], baseline_reports
assert set(baseline_reports["draft"]["warnings"]) <= set(baseline_reports["base"]["warnings"])
removed_warnings = sorted(set(baseline_reports["base"]["warnings"]) - set(baseline_reports["draft"]["warnings"]))

pin = json.loads((root / "docs/n1-source-snapshot.json").read_bytes())["kanjivg"]
converter = hashlib.sha256((root / "tools/generate_strokes.py").read_bytes().replace(b"\r\n", b"\n")).hexdigest()
assert converter == pin["converter"]["normalizedSha256"]
stroke_rows = json.loads((root / "docs/n1-sources/batch-188-stroke-evidence.json").read_bytes())
assert len(stroke_rows) == 10
for row in stroke_rows:
    assert row["converterNormalizedSha256"] == converter and row["revision"] == pin["revision"]
    assert hashlib.sha256((root / "strokes" / (row["kanji"] + ".json")).read_bytes()).hexdigest() == row["runtimeSha256"]
new_paths = [f"kanji/{ch}.md" for ch in ledger["membership"]] + [f"words/{w}.md" for w in new_words]
rare = []
for name in new_paths:
    for ch in sorted(set((root / name).read_text("utf-8"))):
        if any(lo <= ord(ch) <= hi for lo, hi in [(0x2E80, 0x2FDF), (0x3400, 0x4DBF), (0xF900, 0xFAFF), (0x20000, 0x2FFFF)]):
            rare.append({"article": name, "character": ch, "codepoint": f"U+{ord(ch):04X}"})
assert not rare, rare

pool = [exposure.PCard(ch, fm) for ch, (fm, _) in kc.items()]
by_id = {c.kanji: c for c in pool}
starter = [c for c in pool if "starter" in c.tags]
regressions = []

record = {"base": base, "newArticles": len(new_paths), "newArticleLintErrors": report.errors,
          "newArticleLintWarnings": report.warnings, "verifiedLegacyAliasWarnings": verified_aliases, "preExistingLint": baseline_reports,
          "removedBaselineWarnings": removed_warnings,
          "baselineScope": {"kanji": reused_k, "words": sorted(reused_w)},
          "frozenConverterNormalizedSha256": converter, "tenRuntimeStrokeHashesMatchPinnedConversion": True,
          "newArticleRareHanCharacters": rare, "correctedPaddingCases": regressions,
          "limits": "Exact base Git blobs and retained lint/reachability ports, not a native Android run or native-speaker review. Baseline equality is not approval of those older omissions. Full dictionary inventory and one-holder exposure remain separate gates."}
(files / "b188-local-proofs.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"newArticles": len(new_paths), "newErrors": len(report.errors), "newWarnings": len(report.warnings), "verifiedLegacyAliasWarnings": len(verified_aliases),
                  "unchangedBaselineErrors": len(baseline_reports["draft"]["errors"]), "remainingBaselineWarnings": len(baseline_reports["draft"]["warnings"]),
                  "rareHan": rare, "correctedPaddingChecks": len(regressions)}, ensure_ascii=False))
