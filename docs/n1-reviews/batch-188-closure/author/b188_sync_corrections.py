"""Synchronize B188's bounded corrections, source evidence and unchanged reading identities."""
import hashlib
import json
import subprocess
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
initial = json.loads((files / "b188-panel-state.json").read_bytes())["snapshot"]
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == initial
changed = subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
     "diff", "--name-only", "--", "kanji", "words"]).decode().splitlines()
assert len(changed) == 18, changed
ledger_path = root / "docs/n1-sources/batch-188-progress.json"
selection_path = root / "docs/n1-sources/batch-188-jmdict-selection.json"
external_path = root / "docs/n1-sources/batch-188-external-evidence.json"
ledger = json.loads(ledger_path.read_bytes())
selection = json.loads(selection_path.read_bytes())
external = json.loads(external_path.read_bytes())
expansion = files / "b188-review-evidence/dictionary-expansion"
new_selection = json.loads((expansion / "selection.json").read_bytes())
assert "reviewCorrections" not in ledger["sources"]
assert len(selection["entryIds"]) == 242 and len(new_selection["entryIds"]) == 244
selection["entryIds"] = new_selection["entryIds"]
selection["requestedForms"].update(new_selection["newForms"])
selection["inspection"].update(completeFamiliesRead=244, reviewExpansionPartsFullyRead=1)
selection["limits"] = (
    "All244 complete pinned families inspected:242 before initial review and two complete "
    "review-added comparison families. Original evidence remains preserved. Dictionary "
    "recognition is not a frequency measurement or native-speaker approval."
)


def line(text, prefix):
    matches = [item for item in text.splitlines() if item.startswith(prefix)]
    assert len(matches) == 1, (prefix, matches)
    return matches[0]


reused = []
for row in ledger["changedReusedPassages"]:
    path = row["article"]
    text = (root / path).read_text("utf-8")
    if path == "words/肝.md" and row["after"].startswith("[胆]"):
        row["after"] = line(text, "[胆]")
    if path == "kanji/肝.md":
        assert row["before"] == row["after"] + "\n"
        assert text.endswith((row["before"], row["after"]))
        if not text.endswith("\n"):
            target = root / path
            target.write_bytes(target.read_bytes() + b"\n")
        continue
    assert row["after"] in text, path
    reused.append(row)
for path, before_prefix, after_prefix in (
    ("kanji/行.md", "- Special on readings:", "- Learn each compound's reading:"),
    ("kanji/肝.md", "- 肝 (きも)", "- 肝 (きも)"),
):
    base = subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "show", ledger["baseCommit"] + ":" + path]
    ).decode("utf-8").replace("\r\n", "\n")
    reused.append({"article": path, "before": line(base, before_prefix),
                   "after": line((root / path).read_text("utf-8"), after_prefix)})
ledger["changedReusedPassages"] = reused
assert len({row["article"] for row in reused}) == 19
row = next(row for row in ledger["wordQuizAudit"]["directExclusions"] if row["word"] == "胴")
assert "額" not in row["exclude"]
row["exclude"].append("額")
ledger["wordQuizAudit"]["evidence"] = (
    "Complete pinned families1454010 sense3 and1207500 sense1, the actual額 article and the "
    "initial sampled frame; amount label support a direct胴/額 exclusion. This is ambiguous "
    "displayed English, not unrestricted Japanese synonymy. Corrected exact initial/current "
    "regressions and original-reviewer confirmations remain pending."
)
ledger["sources"]["dictionaryChecks"] = (
    "All244 complete families inspected:242 before initial review and two complete額 families "
    "in one review expansion. The actual額 card and complete1454010 and1419050 families were "
    "rechecked. All mapped baseline and reused articles and the previously recorded comparison "
    "scope remain covered."
)
ledger["sources"]["reuseDecisions"]["legacyLintBoundary"] = (
    "Current batch audit and strict new-article lint have no errors. The exact base has five "
    "errors and72 warnings. The reused draft retains those five errors and69 warnings; the "
    "missing-Metadata warnings on店,行 and足 are removed. Three new primary-array warnings "
    "for胆/肝,脅/おどかす and脚/足 are verified by the current spelling/sense auditor, bringing "
    "the raw combined report to five errors and72 warnings. The original source wording "
    "conflated the remaining inherited count with the base count; its original snapshot "
    "and reports are preserved."
)
ledger["sources"]["reviewCorrections"] = {
    "initialSnapshot": initial,
    "status": "Authored; corrected validation and original-reviewer confirmation pending.",
    "changedArticles": changed,
    "meaningPairs": [["胴", "額"]],
    "pairEvidence": "1454010 sense3 (drum frame) and1207500 sense1 (picture frame); actual initial sampled label L2650, frame; amount. A direct English-label guard, not a Japanese synonym claim.",
    "selectorHeaderChanges": {"words/胴.md": {"quiz_exclusions_added": ["額"]}},
    "translation": "脅す's passive example no longer asserts that the threatened person revealed the secret; the outcome is explicitly unstated.",
    "learnerCoverage": (
        "胆 names the organ with pinned胆のう/たんのう while distinguishing the practised courage "
        "branch. 肝 explains胆/きも's recognition-only gallbladder/spirit branches without "
        "sense-number or mapping jargon. 脚/腸 retain literal source-only row markers but use "
        "plain recognition/practice wording. 行's summary no longer restrictsアン to religious uses."
    ),
    "personExample": (
        "Actual Digital Daijisenおびやかす sense1 supplies a short person-intimidation pattern. "
        "The lemma mark is expanded, the source is linked, and this one brief clause contrasts "
        "with the two existing endangering examples. No complete entry or automated Weblio "
        "example list is copied."
    ),
    "navigation": (
        "Eight comparison links across肺,店舗,肺炎,胴,行脚 and舗装 word articles and the肺 "
        "kanji card. Also link newly available胆 from the touched肝 card; this makes that "
        "previously newline-only reused change substantive."
    ),
    "optionalPolish": "脅威's noun-pattern note now matches its examples and the competitor gloss is clearer;胴体 uses characters for文字;胴 drops a vague historical aside.",
    "unchangedBoundaries": (
        "No word title, reading, primary array, level, frozen row, curated key, membership or "
        "required reciprocal mapping changes. Characterトウ is not evidence that the standalone "
        "noun胴/どう has an alternateとう pronunciation."
    ),
    "reviewProcess": (
        "All actual model families and complete30-article returns verified. GPT and Grok "
        "initials passed seriality. Claude's original two-tool response is noncompliant and "
        "preserved; full serial correctness replay by the original reviewer remains mandatory. "
        "Failed calls and original reports remain preserved."
    ),
    "limits": "Source-backed author reconciliation and proposed fixes, not independent closure or publication.",
}
external["reviewSourceEvidence"] = {
    "inspected": "2026-12-02",
    "newDictionaryFamilies": new_selection["newForms"],
    "completeAddedFamiliesRead": 2,
    "pairSenses": {"胴/額": "1454010 sense3 has drum frame;1207500 sense1 has picture frame.1207510 is the separate forehead word, notがく."},
    "anatomy": "1419050 lists胆嚢 and胆のう, readingたんのう, gallbladder. The rare胆囊 spelling is not introduced. Existing author-inspected胆/きも evidence distinguishes gallbladder, courage and spirit.",
    "freshObservations": [
        {
            "url": "https://www.kanjipedia.jp/kotoba/0001513700",
            "entry": "脅かす/おびやかす",
            "finding": "The actual heading and reading confirm separate frightening and endangering senses. Its humanity/environment example belongs to endangering, so it was not used as the missing intimidation example.",
        },
        {
            "url": "https://www.weblio.jp/content/%C2%A0%E8%84%85%E3%81%8B%E3%81%99",
            "publisher": "Digital Daijisen, Shogakukan, hosted by Weblio",
            "entry": "おびや‐か・す【脅かす】, sense1",
            "shortClause": "刃物で人を―・す",
            "finding": "The explicitly labeledおびやかす entry supplies this person-intimidation pattern. The runtime article expands only the headword mark. The separateおどかす entry and lower machine-generated example list are not the evidence.",
            "extractionLimit": "The complete relevant dictionary section returned; only the trailing site navigation was truncated. No full definition or entry is copied into the archive.",
        },
    ],
    "priorSourceQuestions": (
        "胞's womb association and脚's physical-support use are already in the author-inspected "
        "characterEntries, with exact source URLs. Those records must be read during correctness "
        "confirmation; they are attributed observations, not successful independent web retrieval. "
        "A missing frozen English gloss is not itself a contradiction. No denied external URL was retried."
    ),
    "searchLimits": (
        "The first intimidation-example search returned only irrelevantおどかす/おどかし results; "
        "it was not used as evidence. The second search led to an actual inspected Daijisen entry."
    ),
    "limits": "Pinned full families and attributed author web observations; no independent fresh web, native-speaker, device or arbitrary-pool certification.",
}
ledger["status"] = "Review corrections authored; confirmation pending"
for path, value in ((ledger_path, ledger), (selection_path, selection), (external_path, external)):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
payload = (expansion / "families.xml").read_bytes()
(root / "docs/n1-sources/batch-188-jmdict.xml").write_bytes(payload)
print(json.dumps({"initialSnapshot": initial, "changedArticles": len(changed),
                  "completeFamilies": 244, "addedDirectPairs": 1,
                  "xmlSha256": hashlib.sha256(payload).hexdigest(),
                  "runtimePublished": False}))
