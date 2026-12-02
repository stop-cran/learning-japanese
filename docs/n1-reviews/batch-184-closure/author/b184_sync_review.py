"""Synchronize exact source families and derived ledger fields after review edits."""
import difflib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

root = Path.cwd()
files = Path(__file__).parent
folder = root / "docs" / "n1-sources"
ledger_path = folder / "batch-184-progress.json"
ledger = json.loads(ledger_path.read_bytes())
initial = json.loads((files / "b184-panel-state.json").read_bytes())["snapshot"]


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.quotepath=false", "-c", "core.autocrlf=false", *args])


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


def metadata(name):
    return yaml.safe_load((root / name).read_text("utf-8").split("---", 2)[1])


assert git("rev-parse", "HEAD").decode().strip() == initial
assert not git("diff", "--cached", "--name-only").strip()
assert (files / "b184-before-review-corrections" / "binding.json").exists()
assert "reviewCorrections" not in ledger["sources"]
changed = git("diff", "--name-only", initial, "--", "kanji", "words").decode().splitlines()
assert len(changed) == 15
header_changes = {}
for name in changed:
    old = yaml.safe_load(git("show", initial + ":" + name).decode().split("---", 2)[1])
    new = metadata(name)
    if old != new:
        keys = sorted(k for k in old.keys() | new.keys() if old.get(k) != new.get(k))
        header_changes[name] = keys
assert header_changes == {
    "kanji/租.md": ["title"],
    "words/名称.md": ["quiz_exclusions"],
    "words/秩序.md": ["quiz_exclusions"],
}

passages = []
reused = {row["article"] for row in ledger["changedReusedPassages"]}
assert len(reused) == 17
for name in sorted(reused):
    baseline = git("show", ledger["baseCommit"] + ":" + name)
    before = baseline.decode("utf-8").replace("\r\n", "\n")
    after = (root / name).read_text("utf-8")
    old, new = before.split("\n\n"), after.split("\n\n")
    operations = [row for row in difflib.SequenceMatcher(a=old, b=new, autojunk=False).get_opcodes()
                  if row[0] != "equal"]
    if any(kind != "replace" for kind, *_ in operations):
        passages.append({"article": name, "before": before, "after": after})
    else:
        rebuilt = before
        for _, a, b, c, d in operations:
            previous, following = "\n\n".join(old[a:b]), "\n\n".join(new[c:d])
            assert previous and rebuilt.count(previous) == 1, name
            passages.append({"article": name, "before": previous, "after": following})
            rebuilt = rebuilt.replace(previous, following, 1)
        assert rebuilt == after, name
    style = "\r\n" if b"\r\n" in baseline else "\n"
    (root / name).write_bytes(after.replace("\n", style).encode("utf-8"))
ledger["changedReusedPassages"] = passages
for row in ledger["kanjiQuizAudit"]["directExclusions"]:
    meta = metadata(f"kanji/{row['kanji']}.md")
    row["exclude"] = meta.get("quiz_exclusions", [])
    ledger["quizAudit"][row["kanji"]] = {
        "title": meta["title"], "distractors": meta["distractors"],
        "labels": [metadata(f"kanji/{ch}.md")["title"] for ch in meta["distractors"]],
    }
for row in ledger["wordQuizAudit"]["directExclusions"]:
    row["exclude"] = metadata(f"words/{row['word']}.md").get("quiz_exclusions", [])
for row in ledger["readingDispositions"]:
    if row["kanji"] == "禍" and row["reading"] == "わざわい":
        assert row["entryIds"] == ["1295080", "2261020"]
        row["entryIds"] = ["1295080"]
        row["reason"] += " The separate archaic まが family 2261020 is a contrast, not evidence for わざわい."

selection_path = folder / "batch-184-jmdict-selection.json"
selection = json.loads(selection_path.read_bytes())
expansion = json.loads((files / "b184-review-evidence" / "selection.json").read_bytes())
assert len(selection["entryIds"]) == 216
assert not set(selection["entryIds"]) & set(expansion["entryIds"])
selection["entryIds"] = sorted(selection["entryIds"] + expansion["entryIds"])
assert len(selection["entryIds"]) == 225
selection["requestedForms"].update({
    "黄金": ["1181860", "2839304"], "家賃": ["1192270"], "氏名": ["1311060"],
    "体系": ["1409390"], "題": ["1415470"], "題名": ["1415490"],
    "地名": ["1421500"], "名字": ["1604730"],
})
selection["inspection"].update(completeFamiliesRead=225, reviewExpansionPartsFullyRead=1)
selection["limits"] = (
    "All 225 complete families inspected: nine initial parts, one author expansion, and nine "
    "complete review-comparison families in one bounded part. No-match queries are not assertions of nonexistence.")
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

xml = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
              pinned_hash("continuation-20261201"), selection["entryIds"])
assert len(ET.fromstring(xml)) == 225
(folder / "batch-184-jmdict.xml").write_bytes(xml)
save(selection_path, selection)

external_path = folder / "batch-184-external-evidence.json"
external = json.loads(external_path.read_bytes())
source_clauses = json.loads((files / "b184-review-evidence" / "source-clauses.json").read_bytes())
external["reviewSourceEvidence"] = source_clauses
external["reviewComparisonFamilies"] = expansion["entryIds"]
save(external_path, external)
ledger["sources"]["dictionaryChecks"] = (
    "All 225 complete families read: nine initial parts, one author expansion and nine review-comparison "
    "families in one part. Restrictions, full families and selected senses inspected; historical pins, "
    "identities and sourced levels preserved. No-match queries do not prove nonexistence.")
ledger["sources"]["reviewCorrections"] = {
    "initialSnapshot": initial, "state": "Original-reviewer confirmations pending.",
    "changedArticles": changed, "selectorHeaderChanges": header_changes,
    "meaningPairs": [
        ["秩序", "体系"], ["名称", "題名"], ["名称", "地名"],
        ["名称", "氏名"], ["名称", "名字"], ["名称", "題"],
    ],
    "meaningRationale": "The reported system/order and title/place-name overlaps are directly excluded. Full-name and surname labels are also sampled for the unqualified name prompt; 題 has an ordinary title sense and needs a direct partial-pool check. These direct pairs concern ambiguous displayed labels, not unrestricted sentence substitution or transitive exclusion cliques.",
    "readingTable": "黄 now exemplifies オウ with verified 黄金/おうごん; special 硫黄 remains linked only as a whole-word common word. Its separate こがね family is retained.",
    "renting": "租 now says tax; renting, explains paid borrowing and glosses みつぎ/ちんがり, contrasting ordinary housing rent 家賃. Kanjipedia verifies the borrowing direction.",
    "learnerClarity": "Remove the 禅 direction error and 禍 reuse jargon, give 石文/いしぶみ with the ひ spelling restriction, link substantive comparisons, correct 発祥's description of researching, and add kana beside three alternate spellings.",
    "taxClaim": "Keep the valid imposed-tax meaning of 課税; the actual Seisenban entry and existing 課税 article support it. Add a direct citation rather than delete evidence-backed teaching.",
    "monumentReading": "Retain いしぶみ without inventing a rarity label. The actual university PDF attests 碑（いしぶみ）を読む in a lecture title; the learner source note explicitly does not claim frequency.",
    "troubleExample": "Simplify the second 禍根 sentence to remove the disputed conflict relation. This is a clarity edit, not proof that the original cause-of-conflict translation contradicted the noun's meaning.",
    "lexicalZen": "Supply actual Daijisen and Seisenban noun entries for ぜん, including the latter's historical succession sense. A character on reading セン alone does not establish a lexical alternative; the reviewer must reassess the bounded uncertainty, not infer universal absence.",
    "sourceAccess": "Twenty-one short source records are bound to successful author-fetch timestamps and result hashes. Initial reviewer web fetches were denied; these are not attributed to independent fresh retrieval.",
    "processDeviation": "The initial Claude run violated the one-call constraint with three simultaneous denied web fetches. Its original failed trace is retained. A complete serial correctness re-check, not merely a prose-diff confirmation, is required before acceptance.",
    "limits": "Fresh selector checks are required because three headers changed. No native-selector, phone, native-speaker or whole-set acceptance is claimed.",
}
save(ledger_path, ledger)
print(json.dumps({"changedArticles": len(changed), "families": 225,
                  "headerChanges": header_changes, "sourceClauses": len(source_clauses["sourceClauses"])}))
