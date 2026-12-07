"""Record measured author revisions, preserving the initial draft and failed probes."""
from pathlib import Path
import hashlib
import json

F, ROOT = Path(__file__).parent, Path.cwd()
OUT = F / "b209-author-revision-v2.json"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def read(name):
    return json.loads((F / name).read_bytes())


def cases(name):
    return {(row["head"], row["typed"]): row for row in read(name)["cases"]}


assert not OUT.exists()
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
current = read("b209-native-type-draft-v2/report.json")
assert current["manifestSha256"] == sha(manifest_raw)
old = cases("b209-native-type-draft-v1/installed.json")
control = cases("b209-native-type-draft-v2/without-target-declarations.json")
installed = cases("b209-native-type-draft-v2/installed.json")
assert len(old) == 33 and len(control) == len(installed) == 35
assert set(installed) - set(old) == {("忠恕", "とんこう"), ("惇厚", "ちゅうじょ")}
grades = [change for change in current["changes"]
          if change["before"]["verdict"] != change["after"]["verdict"]
          or change["before"]["matched"] != change["after"]["matched"]]
hints = [change for change in current["changes"]
         if change["before"]["hint"] != change["after"]["hint"]]
revision_grades = [{"before": row, "after": installed[key]} for key, row in old.items()
                   if (row["verdict"], row["matched"])
                   != (installed[key]["verdict"], installed[key]["matched"])]
assert len(current["changes"]) == 24 and len(grades) == 7 and len(hints) == 22
assert len(revision_grades) == 2
controls = [key for key in installed if key[0] in ("ちょっと", "にわたって", "ぜひ", "ぜひとも")]
assert len(controls) == 4 and all(old[key] == control[key] == installed[key] for key in controls)
meaning_before = (F / "b209-native-words/meaning-draft-v1/stdout.tsv").read_text("utf-8").splitlines()
meaning_after = (F / "b209-native-words/meaning-draft-v2/stdout.tsv").read_text("utf-8").splitlines()
before_result, = [line for line in meaning_before if line.startswith("result\t")]
after_result, = [line for line in meaning_after if line.startswith("result\t")]
assert before_result == "result\tmeaning\t5830\t41\t39\t31488\t31488\t9984\t772"
assert after_result == "result\tmeaning\t5830\t41\t39\t31488\t31488\t9984\t0"
record = {
    "baseCommit": "48921d4f1b586fd53e14c2e9c91a31f3487a2a3f",
    "status": "Corrected author draft; independent review and publication pending.",
    "contentVersion": manifest["contentVersion"], "manifestSha256": sha(manifest_raw),
    "originalDraft": "b209-draft-v1", "allOriginalEvidencePreserved": True,
    "rulings": [
        "Ruling: add a direct 忠恕/惇厚 meaning guard and reciprocal Type alternatives. Complete families 1717490 and 1614860 support the displayed sincerity/consideration/kindheartedness overlap, and the actual selector exposed both labels. This is bounded quiz credit, not unrestricted sentence substitution.",
        "Ruling: preserve the two genuine overlap pairs, then use honest model-spelling cues for unrecognized aliases. Do not create fake word IDs or call 敦厚, 総菜, 炯眼, しゆい or えげん invalid Japanese.",
        "Ruling: retained おかず declares 惣菜 explicitly and cues お or 惣; the article discloses that the separate spelling 総菜 is not accepted. Existing identity, reading, title, level and exclusions remain intact.",
        "Ruling: extend the batch auditor only for separately recorded additive retained-word Type alternatives, with exact raw declarations, preserved prior ordering and manifest-backed targets. It does not alter the app grader or exempt unrelated metadata.",
    ],
    "otherCorrections": [
        "Replace 主食's mistaken related citation 1500550 (副食) with its inspected family 1325640.",
        "Remove lint-triggering 'simply' in 忠恕 and 慧 without changing the conscience/loyalty or insight/eyesight boundaries.",
    ],
    "wordMeaning": {"before": before_result, "after": after_result,
                    "scope": "Same 41 literal pairs and pools; 772 observed exposures fall to zero."},
    "type": {
        "parsedWordsPerStage": 5830, "currentCasesPerStage": 35,
        "originalCases": 33, "addedInputs": [["忠恕", "とんこう"], ["惇厚", "ちゅうじょ"]],
        "changedRowsAgainstCurrentControl": 24,
        "gradeChangesAgainstCurrentControl": grades,
        "hintChangedRowsAgainstCurrentControl": 22,
        "gradeChangesAgainstFirstDraftOnSharedInputs": revision_grades,
        "unchangedControls": [list(key) for key in controls],
        "qualification": "Seven grade changes against the current declaration-free control are not seven changes from the first draft. Only the two new written ethical-word alternatives change grades on its 33 shared inputs; the meal alternatives were already present.",
    },
    "auditCode": {
        "red": "b209-audit-tests-red.txt", "redResult": "115 tests; six expected failing subcases.",
        "targetedGreen": "115 tests passed.",
        "fullSuite": "b209-tools-unittest-green.txt", "fullSuiteResult": "520 tests passed.",
        "fullSuiteSha256": sha((F / "b209-tools-unittest-green.txt").read_bytes()),
        "scope": "Audit helper plus legacy audit integration; no app behavior change.",
    },
    "limits": [
        "Finite selected pairs, pools and inputs, not exhaustive language or arbitrary-pool safety.",
        "Native Kanji and Type use the real pinned core; Word MC uses exact extracted selectors and the recorded enum stand-in.",
        "No native feedback wording, Android reader, database/importer/scheduler, phone or font verification.",
        "Rendering, final rubric scoring and independent review remain pending.",
    ],
}
OUT.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"wordMeaningBefore": 772, "wordMeaningAfter": 0,
                  "controlGradeChanges": len(grades), "firstDraftGradeChanges": len(revision_grades),
                  "hintChangedRows": len(hints), "contentVersion": manifest["contentVersion"]}))
