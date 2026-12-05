"""Reproduce baseline lint and classify every raw B202 diagnostic without hiding it."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys

import n1lib
import n1_batch_tool as lint

root, files = Path.cwd(), Path(__file__).parent
ledger = json.loads((root / "docs/n1-sources/batch-202-progress.json").read_bytes())
run_label = sys.argv[1]
raw_dir = files / ("b202-gates-" + run_label)
base = ledger["baseCommit"]
members = ledger["membership"]
new_words = {r["article"][6:-3] for r in ledger["supportMappings"] if r["newArticle"]}
reused = {r["article"] for r in ledger["changedReusedPassages"]}
current_k, current_w = n1lib.load_cards()
old_k = {k: v for k, v in current_k.items() if k not in members}
old_w = {w: v for w, v in current_w.items() if w not in new_words}
old_texts, bindings = {}, {}
sha = lambda raw: hashlib.sha256(raw).hexdigest()
for name in sorted(reused):
    raw = subprocess.check_output(["git", "show", f"{base}:{name}"])
    text = raw.decode("utf-8").replace("\r\n", "\n")
    old_texts[name] = text
    collection = old_k if name.startswith("kanji/") else old_w
    collection[name.split("/")[1][:-3]] = n1lib.parse(text)
    bindings[name] = {"baseGitSha256": sha(raw), "currentNormalizedSha256": sha(
        root.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n"))}
targets_k = members + sorted(name[6:-3] for name in reused if name.startswith("kanji/"))
targets_w = new_words | {name[6:-3] for name in reused if name.startswith("words/")}
targets_w |= {w for w, (m, _) in current_w.items()
              if m and set(targets_k) & set(m.get("kanji", []))}
source, dictionary = n1lib.source_index(), n1lib.build_jmdict_cache()
reports = {}
for label, kc, wc in (("current", current_k, current_w), ("baseline", old_k, old_w)):
    report = lint.Report()
    titles = {(m.get("title") or "").strip().lower(): c for c, (m, _) in kc.items() if m}
    for c in targets_k:
        if c in kc:
            lint.lint_kanji(report, c, source, kc, wc, titles, dictionary, strict=c in members)
    for w in sorted(targets_w):
        if w in wc:
            lint.lint_word(report, w, kc, wc, dictionary, strict=w in new_words)
    reports[label] = {"errors": report.errors, "warnings": report.warnings}
raw_lint = (raw_dir / "lint.txt").read_text("utf-8")
for key, prefix in (("errors", "ERROR "), ("warnings", "WARN  ")):
    observed = [line[len(prefix):] for line in raw_lint.splitlines() if line.startswith(prefix)]
    assert Counter(observed) == Counter(reports["current"][key]), key
new_errors = Counter(reports["current"]["errors"]) - Counter(reports["baseline"]["errors"])
new_warnings = Counter(reports["current"]["warnings"]) - Counter(reports["baseline"]["warnings"])
alias = "kanji/亘.md: わた.る example にわたって does not declare 亘 in kanji:"
assert not new_errors and new_warnings == Counter({alias: 1})
for name in sorted(reused):
    if not name.startswith("kanji/"):
        continue
    old = old_texts[name]
    new = root.joinpath(*name.split("/")).read_bytes().decode("utf-8").replace("\r\n", "\n")
    old_meta, new_meta = n1lib.parse(old)[0], n1lib.parse(new)[0]
    if name == "kanji/布.md":
        old_meta.pop("distractors")
        new_meta.pop("distractors")
    assert old_meta == new_meta, name
    assert old.split("## Readings\n", 1)[1].split("## Common words", 1)[0] == new.split(
        "## Readings\n", 1)[1].split("## Common words", 1)[0], name

proverb = "心頭を滅却すれば火も亦涼し"
assert any(k[0] == proverb for k in dictionary["entries"]["2850822"]["k"])
assert current_w[proverb][0]["word"] == proverb
signals = []
for line in (raw_dir / "meta_scan.txt").read_text("utf-8").splitlines():
    match = re.match(r"\s*(.+\.md):(\d+): (.+)", line)
    if not match:
        continue
    filename, number, detail = match.groups()
    name = "kanji/" + filename
    text = root.joinpath(*name.split("/")).read_bytes().decode("utf-8").replace("\r\n", "\n")
    actual_line = text.splitlines()[int(number) - 1]
    if name in old_texts and actual_line in old_texts[name].splitlines():
        disposition = "unchanged-baseline-line"
    elif name == "kanji/也.md" and detail.startswith("助動 "):
        assert "なり［助動］" in actual_line
        disposition = "dictionary-entry-heading-not-a-word-example"
    elif name == "kanji/亨.md" and detail.startswith("字通 "):
        assert "[字通," in actual_line
        disposition = "dictionary-name-not-a-word-example"
    elif re.fullmatch(r"(心頭 1793840|滅却 1532970) not listed part of " + proverb, detail):
        component, entry_id = detail.split()[:2]
        assert any(k[0] == component for k in dictionary["entries"][entry_id]["k"])
        assert proverb in actual_line and "../words/" + proverb + ".md" in actual_line
        assert any(line.startswith("Metadata:") and "2850822" in line for line in text.splitlines())
        assert entry_id in current_w[proverb][1]
        disposition = "component-family-within-declared-whole-proverb"
    elif detail.endswith("not listed part of 如露亦如電"):
        assert detail.startswith("如露 1650920 ") and "如露亦如電" in actual_line
        disposition = "watering-can-headword-is-not-this-Buddhist-expression"
    elif name == "kanji/亘.md" and detail == "求め 1229340 not listed part of 求める":
        assert "求める" in actual_line and "1229350" in text
        disposition = "noun-substring-not-the-cited-verb"
    elif name == "kanji/亦.md" and detail == "重ね 1335810 not listed part of 重ねる":
        assert "重ねる" in actual_line and "1335830" in text
        disposition = "noun-substring-not-the-cited-verb"
    else:
        raise AssertionError(("Unreconciled raw metadata signal", line))
    signals.append({"raw": line, "sourceLine": actual_line, "disposition": disposition})
assert len(signals) == 75
options = (raw_dir / "reading_options.txt").read_text("utf-8")
hits = [line.strip() for line in options.splitlines() if "HIT (can be drawn):" in line]
assert hits == ["HIT (can be drawn): unlisted reading の (--extra list) is offered by card(s) 之 野"]
plan = json.loads((files / "b202-reverse-plan.json").read_bytes())
assert current_k["布"][0]["distractors"] == plan["proposedDistractors"] == ["右", "左", "内"]
assert all(not case["reachableAsWrong"] and set(case["deficits"]) == {"0"}
           for case in plan["cases"] if case["phase"] == "proposed")
green_path = files / "b202-native-reading" / run_label / "report.json"
green = json.loads(green_path.read_bytes())
assert green["exitCode"] == 0
assert green["contentVersion"] == json.loads((root / "manifest.json").read_bytes())["contentVersion"]
record = {
    "baseCommit": base, "contentVersion": green["contentVersion"], "reusedBindings": bindings,
    "baselineReproduction": reports,
    "lintReconciliation": {
        "inheritedCurrentErrors": len(reports["current"]["errors"]),
        "inheritedCurrentWarnings": len(reports["current"]["warnings"]) - 1,
        "newWarnings": [alias],
        "aliasDisposition": "Canonical kana-headed article deliberately has kanji: []; its explicit に亘って alias, exact lexical family2013910, reading allocation and reciprocal map are checked by audit_n1_batch. Do not invent a kanji in the canonical spelling.",
    },
    "metadataSignals": signals, "metadataCounts": dict(Counter(r["disposition"] for r in signals)),
    "readingOptionsRawHit": {
        "raw": hits[0],
        "disposition": "Conservative fallback-tier union in reading_options.analyse includes the tier even when all curated outcomes fill the three slots. Exact reading_exposure enumeration has no deficit and no hit; native1280-question replay confirms zero sampled hits after the47-hit red witness.",
        "proposedPlanSha256": sha((files / "b202-reverse-plan.json").read_bytes()),
        "nativeGreenReportSha256": sha(green_path.read_bytes()),
    },
    "quizSafetyScopeError": "The first expanded author-final invocation incorrectly passed retained N2 布 to the N1-only membership checker. Preserve that diagnostic. The corrected adapter keeps the five new N1 members here; reading exposure/options and native/shape proofs still cover 布.",
    "launcherCorrection": "The first post-integration direct invocation of the legacy reverse port lacked its n1lib module. It stopped before loading content. Subsequent legacy ports and this diagnostic run use b171_legacy_check.py, which binds the current worktree, exact gzip pin and retained cache explicitly. Native replays completed independently before that launcher failure.",
    "adapterCorrection": "The first integrated diagnostic adapter reproduced the lint and metadata checks, then sought a nonexistent baseline native report because its comparison loop shadowed the requested run label. The failing script is preserved as b202-author-diagnostics-label-shadow.py; run_label now addresses the existing integrated native report. No content or raw diagnostic was changed.",
    "rawHashes": {name: sha((raw_dir / name).read_bytes())
                  for name in ("lint.txt", "meta_scan.txt", "reading_options.txt", "quiz_safety.txt")},
    "limits": "Raw outputs are preserved, not reclassified as zero-error runs. Baseline reproduction uses exact affected Git blobs and the preserved unchanged corpus; neither inherited defects nor native Android/device/arbitrary-pool behavior are newly certified.",
}
(files / "b202-author-diagnostics.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                                  "utf-8", newline="\n")
print(json.dumps({
    "newLintErrors": 0, "inheritedErrors": len(reports["current"]["errors"]),
    "inheritedWarnings": len(reports["current"]["warnings"]) - 1, "intentionalKanaAliasWarnings": 1,
    "metadataSignalsReconciled": len(signals), "metadataCounts": record["metadataCounts"],
    "conservativeReadingSignalsReconciled": len(hits),
}, ensure_ascii=False))
