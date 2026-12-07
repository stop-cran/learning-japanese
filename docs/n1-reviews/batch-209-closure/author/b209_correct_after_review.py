"""Bind the review corrections without overwriting any initial review evidence."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import subprocess

import yaml

F, ROOT = Path(__file__).parent, Path.cwd()
INITIAL = "b844f9b66ce9a01855f5dd07a466ca3d22f22e1e"
sha = lambda data: hashlib.sha256(data).hexdigest()
normalize = lambda data: data.replace(b"\r\n", b"\n")


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


def reference(name):
    raw = (F / name).read_bytes()
    return {"file": name, "sha256": sha(raw)}


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == INITIAL
path = ROOT / "docs" / "n1-sources" / "batch-209-progress.json"
prior = subprocess.check_output(["git", "show", INITIAL + ":docs/n1-sources/batch-209-progress.json"])
assert normalize(path.read_bytes()) == prior
ledger = json.loads(prior)
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "dd8ea675258e6a6f"
inventory = json.loads((F / "b209-draft-v3" / "inventory.json").read_bytes())
payloads, revised, changed = {}, {}, []
for name, previous in inventory.items():
    raw = normalize(ROOT.joinpath(*name.split("/")).read_bytes())
    assert sha(raw) == manifest["files"][name], name
    assert previous["sha256"] == sha(subprocess.check_output(["git", "show", INITIAL + ":" + name]))
    payloads[name] = raw
    revised[name] = {"sha256": sha(raw), "bytes": len(raw)}
    if sha(raw) != previous["sha256"]:
        changed.append(name)
assert len(revised) == 22
assert set(changed) == {
    "kanji/厚.md", "kanji/恕.md", "kanji/惇.md", "kanji/惣.md",
    "kanji/慧.md", "words/忠恕.md", "words/惇厚.md", "words/惣菜.md",
}

for row in ledger["kanjiQuizAudit"]["directExclusions"]:
    name = f'kanji/{row["kanji"]}.md'
    current = yaml.safe_load(payloads[name].decode().split("---", 2)[1])
    extra = {"惇": ["衷", "允"], "慧": ["弁", "鋭"]}.get(row["kanji"], [])
    assert current["quiz_exclusions"] == row["exclude"] + extra
    row["exclude"] = current["quiz_exclusions"]
pairs = {tuple(sorted((row["kanji"], other)))
         for row in ledger["kanjiQuizAudit"]["directExclusions"] for other in row["exclude"]}
assert len(pairs) == 49
ledger["kanjiQuizAudit"]["scope"] = (
    "Forty-nine distinct direct pairs for the five active kanji, including the "
    "review-supported 惇/衷, 惇/允, 慧/弁 and 慧/鋭 safeguards. Earlier forty-five- "
    "and fifty-five-pair runs remain historical evidence."
)
row, = [r for r in ledger["changedReusedPassages"] if r["article"] == "kanji/厚.md"]
old = "sincere, warmhearted character; also written 敦厚"
new = "sincere, warmhearted character; Digital Daijisen headword 敦厚"
assert row["after"].count(old) == 1
row["after"] = row["after"].replace(old, new)
assert row["after"] in payloads["kanji/厚.md"].decode()
row["draftNormalizedSha256"] = revised["kanji/厚.md"]["sha256"]
row["reason"] = (
    "Add 惇厚 to コウ and Common words; identify the dictionary headword 敦厚 "
    "without inferring frequency from headword order."
)
support, = [r for r in ledger["supportMappings"] if r["kanji"] == "惇"]
for key in ("reason", "untaggedJustification"):
    assert "under the alternative spelling 敦厚" in support[key]
    support[key] = support[key].replace("under the alternative spelling 敦厚",
                                       "under the headword 敦厚")

type_path = "b209-native-type-review-corrected-v1/report.json"
typed = json.loads((F / type_path).read_bytes())
assert typed["manifestSha256"] == sha(manifest_raw)
grades = [r for r in typed["changes"]
          if (r["before"]["verdict"], r["before"]["matched"])
          != (r["after"]["verdict"], r["after"]["matched"])]
assert len(grades) == 3
assert {r["after"]["head"] for r in grades} == {"惣菜", "おかず"}
assert not any("typing_alternatives" in typed["targetMetadata"][w] for w in ("忠恕", "惇厚"))
assert typed["targetMetadata"]["惣菜"]["typing_hint"] == "Start with 惣 or お"

record = {
    "recordedAtUtc": datetime.now(timezone.utc).isoformat(),
    "initialSnapshot": INITIAL,
    "status": "Author corrections applied; original-reviewer confirmations and publication pending.",
    "contentVersion": manifest["contentVersion"], "manifestSha256": sha(manifest_raw),
    "changedArticles": changed, "runtimeScope": revised,
    "supersedes": [
        "The initial broad 忠恕/惇厚 Type-alternative ruling in sources.authorRevision.",
        "The initial 45-pair Kanji Meaning coverage and 惣-only meal cue.",
        "authorCompletion describes the initial candidate, not completion of this correction round.",
    ],
    "rulings": [
        {"id": "C1-F1", "authorDisposition": "partially resolved",
         "decision": "Name the actual 敦厚 dictionary headwords and deliberate 惇厚 teaching spelling. No frequency ranking is inferred; the recommendation to call one spelling more usual remains unsupported.",
         "evidence": reference("b209-c1-source-adjudication-pending.json")},
        {"id": "C2-F1", "authorDisposition": "resolved",
         "decision": "Add direct 惇/衷 and 惇/允 safeguards and qualified linked comparisons.",
         "evidence": reference("b209-guard-counterexamples/meaning-initial/report.json")},
        {"id": "C2-F2", "authorDisposition": "resolved",
         "decision": "Focus 忠恕's clue on the sourced Confucian principle while preserving its broader dictionary sense; remove the two cross-Type declarations and acceptance prose. Retain the direct Meaning safeguard."},
        {"id": "C2-F3", "authorDisposition": "resolved",
         "decision": "惣菜's cue now allows 惣 or お; the lesson explains the same accepted starts and keeps 総菜 valid but not requested."},
        {"id": "C2-F4", "authorDisposition": "resolved",
         "decision": "Validate old and new raw alternatives against the existing Android-header parser, including hidden-key and same-value malformed rewrites. Retain the separate additive decision and exact retained-body checks.",
         "red": reference("b209-audit-regression-red.txt"),
         "targetedGreen": reference("b209-audit-regression-green.txt"),
         "fullSuite": reference("b209-tools-correction-green.txt"),
         "observed": "Eight failing counterexamples before the fix; all 118 related audit tests and all 523 tools tests pass after it."},
        {"id": "C2-F5", "authorDisposition": "resolved",
         "decision": "Move the existing 如/怒 contrast into Notes without changing or duplicating its linguistic claim."},
        {"id": "C3-F1", "authorDisposition": "resolved",
         "decision": "Define source-only before 惣's reading table, matching the other new kanji."},
        {"id": "C2-addendum-慧", "authorDisposition": "resolved",
         "decision": "Read complete retained 弁 and 鋭 cards, verify the actual senses and add the two direct 慧 pairs. Third-party guards were not treated as transitive.",
         "evidence": reference("b209-kei-guard-counterexamples/meaning-initial/report.json")},
    ],
    "residualSourceObservations": [
        {"url": "https://www.weblio.jp/content/%E5%BC%81",
         "heading": "Digital Daijisen: べん【弁〔辨〕〔辯〕〔瓣〕】",
         "shortClause": "是非・善悪を区別する。わきまえる。",
         "observation": "Fresh headed character entry, sense 1, supports discernment alongside the other senses. The noun entry also separately concerns understanding and distinguishing."},
        {"url": "https://www.kanjipedia.jp/kanji/0001810700",
         "heading": "漢字一字: 慧",
         "observation": "Fresh headed character entry gives さとい/かしこい and a Buddhist discernment sense, consistent with the displayed intelligent/discerning label."},
        {"file": "docs/n1-sources/batch-209-jmdict.xml", "entryId": "1174890",
         "inspection": "Complete existing pinned 鋭い family freshly read; sense 3 includes perceptiveness and discernment. The retained 鋭 card explicitly teaches keen perception."},
    ],
    "type": {"evidence": reference(type_path), "casesPerStage": 31,
             "parsedWordsPerStage": 5829, "changedRows": len(typed["changes"]),
             "gradeChanges": grades,
             "qualification": "Three grading changes against the current declaration-free control, not 22. Four previously accepted cross-sincerity inputs now receive Wrong under the differentiated clues."},
    "optional": "C3's workflow-terminology, おかず wrapping and repeated 惟う-reading polish remain optional and are not part of this correction bundle.",
    "limits": [
        "Author reconciliation is not original-reviewer confirmation. All original reports remain unchanged.",
        "Controlled native witnesses are not arbitrary-pool, full-app, Android, phone or font acceptance.",
        "Dictionary headwords and source spelling order are not corpus-frequency evidence.",
        "Fresh revised render inspection, final rubric and the final 49-pair witness are still pending.",
    ],
}
ledger["status"] = "local-review-corrections-awaiting-confirmation"
ledger["reviewCorrection"] = record
destination = F / "b209-draft-v4"
assert not destination.exists() and not (F / "b209-review-correction-v1.json").exists()
for name, raw in payloads.items():
    copy = destination.joinpath(*name.split("/"))
    copy.parent.mkdir(parents=True, exist_ok=True)
    copy.write_bytes(raw)
save(destination / "inventory.json", revised)
save(F / "b209-review-correction-v1.json", record)
save(path, ledger)
print(json.dumps({"changedArticles": len(changed), "directKanjiPairs": len(pairs),
                  "typeGradeChanges": len(grades), "contentVersion": manifest["contentVersion"]}))
