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
ledger = json.loads((root / "docs/n1-sources/batch-198-progress.json").read_bytes())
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
    "鎮": ("静まる", "鎮まる", "しず.まる"),
    "闘": ("戦う", "闘う", "たたか.う"),
}
expected_warnings = {
    f"kanji/{ch}.md: {raw} example {word} does not declare {ch} in kanji:"
    for ch, (word, spelling, raw) in expected_aliases.items()
}
expected_components = dict(zip("鍛鎌鎮閑閣閥閲闘阻陛",
    ["段", "兼", None, None, "各", "伐", "兌", None, "且", "坒"], strict=True))
assert set(expected_components) == set(ledger["membership"])
expected_errors = set()
verified_structures = []
for ch, component in expected_components.items():
    fm, text = kc[ch]
    structure = ["compound"] if ch == "閑" else ["phonetic-compound"]
    grade = "grade-" + str(index[ch]["metadata"]["grade"])
    expected_prefix = ["jlpt-n1", grade, "structure-unclassified"]
    expected_tags = ["jlpt-n1", grade, *structure]
    assert fm["tags"] == expected_tags and fm.get("phonetic") == component
    entry = ledger["sources"]["characterEntries"][ch]
    assert entry["url"] in text and entry["strokes"] == int(fm["strokes"])
    expected_errors.add(f"kanji/{ch}.md: tags {expected_tags}, expected prefix {expected_prefix}")
    if component is not None:
        expected_errors.add(f"kanji/{ch}.md: unknown keys ['phonetic']")
    verified_structures.append({
        "kanji": ch, "tags": expected_tags, "phonetic": component,
        "source": entry["url"], "inspectedAccount": "See the inspected Kanjipedia formation account in batch-198-external-evidence.json.",
        "disposition": "Retained lint's fixed structure-unclassified prefix and missing optional phonetic key conflict with the current format contract. Current validation passes. Independent linguistic review remains required.",
    })
assert len(report.errors) == len(expected_errors) == 17
assert set(report.errors) == expected_errors, (report.errors, expected_errors)
assert set(report.warnings) == expected_warnings, report.warnings

families = {entry.findtext("ent_seq"): entry for entry in
            ET.parse(root / "docs/n1-sources/batch-198-jmdict.xml").getroot()}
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

resolved_baseline_errors = []
assert baseline_reports["base"]["errors"] == baseline_reports["draft"]["errors"], baseline_reports
for reused in ledger["changedReusedPassages"]:
    name = Path(reused["article"]).stem
    before_cards, after_cards = (base_k, kc) if reused["article"].startswith("kanji/") else (base_w, wc)
    assert before_cards[name][0] == after_cards[name][0], reused["article"]
assert set(baseline_reports["draft"]["warnings"]) <= set(baseline_reports["base"]["warnings"])
removed_warnings = sorted(set(baseline_reports["base"]["warnings"]) - set(baseline_reports["draft"]["warnings"]))

pin = json.loads((root / "docs/n1-source-snapshot.json").read_bytes())["kanjivg"]
converter = hashlib.sha256((root / "tools/generate_strokes.py").read_bytes().replace(b"\r\n", b"\n")).hexdigest()
assert converter == pin["converter"]["normalizedSha256"]
stroke_rows = json.loads((root / "docs/n1-sources/batch-198-stroke-evidence.json").read_bytes())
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
          "newArticleLintWarnings": report.warnings, "verifiedLegacyAliasWarnings": verified_aliases, "verifiedLegacyStructureErrors": verified_structures, "preExistingLint": baseline_reports,
          "resolvedBaselineErrors": resolved_baseline_errors, "removedBaselineWarnings": removed_warnings,
          "baselineScope": {"kanji": reused_k, "words": sorted(reused_w)},
          "frozenConverterNormalizedSha256": converter, "tenRuntimeStrokeHashesMatchPinnedConversion": True,
          "newArticleRareHanCharacters": rare, "correctedPaddingCases": regressions,
          "limits": "Exact base Git blobs and retained lint/reachability ports, not a native Android run or native-speaker review. Baseline equality is not approval of those older omissions. Full dictionary inventory and one-holder exposure remain separate gates."}
(files / "b198-local-proofs.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"newArticles": len(new_paths), "newErrors": len(report.errors), "newWarnings": len(report.warnings), "verifiedLegacyAliasWarnings": len(verified_aliases),
                  "remainingBaselineErrors": len(baseline_reports["draft"]["errors"]), "resolvedBaselineErrors": resolved_baseline_errors, "remainingBaselineWarnings": len(baseline_reports["draft"]["warnings"]),
                  "rareHan": rare, "correctedPaddingChecks": len(regressions)}, ensure_ascii=False))
