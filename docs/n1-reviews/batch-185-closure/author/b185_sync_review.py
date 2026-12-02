"""Rebuild exact B185 evidence and mappings after the authorized content edits."""
import difflib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

root = Path.cwd()
files = Path(__file__).parent
folder = root / "docs/n1-sources"
ledger_path = folder / "batch-185-progress.json"
ledger = json.loads(ledger_path.read_bytes())
initial = json.loads((files / "b185-panel-state.json").read_bytes())["snapshot"]


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
         "-c", "core.autocrlf=false", *args])


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


def metadata(name):
    return yaml.safe_load((root / name).read_text("utf-8").split("---", 2)[1])


assert git("rev-parse", "HEAD").decode().strip() == initial
assert not git("diff", "--cached", "--name-only").strip()
assert "reviewCorrections" not in ledger["sources"]
assert (files / "b185-review-evidence/binding.json").exists()
assert (files / "b185-review-evidence/initial-proofs/inventory.json").exists()
changed = git("diff", "--name-only", initial, "--", "kanji", "words").decode().splitlines()
assert len(changed) == 19, changed
assert git("diff", "--diff-filter=D", "--name-only", initial).decode().splitlines() == ["words/竜.md"]
header_changes = {}
for name in changed:
    if not (root / name).exists():
        continue
    before = yaml.safe_load(git("show", initial + ":" + name).decode().split("---", 2)[1])
    after = metadata(name)
    if before != after:
        header_changes[name] = sorted(
            key for key in before.keys() | after.keys() if before.get(key) != after.get(key))
assert header_changes == {
    "words/厳粛.md": ["quiz_exclusions"], "words/窮屈.md": ["quiz_exclusions"]}
assert len(ledger["supportMappings"]) == 22
ledger["supportMappings"] = [
    row for row in ledger["supportMappings"] if row["article"] != "words/竜.md"]
assert len(ledger["supportMappings"]) == 21
ledger["requiredReciprocalPairs"].remove(["竜", "words/竜.md"])
assert len(ledger["requiredReciprocalPairs"]) == 41
for row in ledger["readingDispositions"]:
    if row["kanji"] == "竜" and row["reading"] == "たつ":
        assert row["selected"] and row["article"] == "words/竜.md"
        row.update(article="words/竜巻.md", entryIds=["1597060"],
                   reason="竜 supplies native たつ in the verified compound 竜巻/たつまき; no standalone-word default reading is inferred.")
ledger["wordQuizAudit"]["directExclusions"] = [
    row for row in ledger["wordQuizAudit"]["directExclusions"] if row["word"] != "竜"]
for row in ledger["wordQuizAudit"]["directExclusions"]:
    row["exclude"] = metadata(f"words/{row['word']}.md").get("quiz_exclusions", [])
assert len(ledger["wordQuizAudit"]["directExclusions"]) == 17
ledger["wordQuizAudit"]["evidence"] = (
    "Complete pinned families and actual labels support two additional direct pairs against 厳重. "
    "The optional standalone 竜 word was deferred, so its reported 辰 pair is not shipped. "
    "Fresh corrected-selector probes and original-reviewer confirmations remain required.")

passages = []
reused = {row["article"] for row in ledger["changedReusedPassages"]}
assert len(reused) == 23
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

selection_path = folder / "batch-185-jmdict-selection.json"
selection = json.loads(selection_path.read_bytes())
assert len(selection["entryIds"]) == 179 and "1262660" not in selection["entryIds"]
selection["entryIds"] = sorted(selection["entryIds"] + ["1262660"])
selection["requestedForms"]["厳重"] = ["1262660"]
selection["inspection"].update(completeFamiliesRead=180, reviewExpansionPartsFullyRead=1)
selection["limits"] = (
    "All 180 complete families inspected: eight initial parts, two author expansions, "
    "and the complete 厳重 comparison family in one review expansion. No-match queries "
    "are not assertions of nonexistence; packet delivery is not proof of reviewer comprehension.")
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

xml = extract((files / "n1-inputs/JMdict_e.gz").read_bytes(),
              pinned_hash("continuation-20261201"), selection["entryIds"])
entries = ET.fromstring(xml)
assert len(entries) == 180
family_ids = {"1590250", "1591970", "1600180"}
reuses = ET.Element("JMdict")
for entry in entries:
    if entry.findtext("ent_seq") in family_ids:
        reuses.append(entry)
assert len(reuses) == 3
ET.indent(reuses, space="  ")
(files / "b185-review-evidence/reuse-families.xml").write_bytes(
    ET.tostring(reuses, encoding="utf-8", xml_declaration=True) + b"\n")
(folder / "batch-185-jmdict.xml").write_bytes(xml)
save(selection_path, selection)

external_path = folder / "batch-185-external-evidence.json"
external = json.loads(external_path.read_bytes())
external["reviewSourceEvidence"] = json.loads(
    (files / "b185-review-evidence/source-clauses.json").read_bytes())
external["reviewComparisonFamilies"] = ["1262660"]
external["reviewFamilyLocations"] = {
    "1590250": "Original primary-1.txt, entry begins at line 452.",
    "1591970": "Original primary-1.txt, entry begins at line 525.",
    "1600180": "Original primary-1.txt, entry begins at line 606.",
}
save(external_path, external)
ledger["sources"]["dictionaryChecks"] = (
    "All 180 complete families read: 179 author families plus the full 厳重 family "
    "for two review comparisons. Restrictions and sense-local flags remain intact. "
    "The three disputed reuse families were already present in primary-1.txt; "
    "confirmation supplies their full entries separately to close the observed read gap.")
ledger["sources"]["reviewCorrections"] = {
    "initialSnapshot": initial,
    "state": "Corrected checks and original-reviewer confirmations pending.",
    "changedArticles": changed,
    "selectorHeaderChanges": header_changes,
    "newWords": 17,
    "requiredReciprocalPairs": 41,
    "meaningPairs": [["厳粛", "厳重"], ["窮屈", "厳重"]],
    "meaningRationale": "Ordinary strict/rigid senses and actually offered labels support direct exclusions, not unrestricted Japanese substitution or a transitive clique.",
    "deferredStandaloneDragon": "Remove the unpublished optional words/竜.md rather than make the primary reading a workaround for an attested alternate appearing as a wrong option. The initial りゅう draft exposed りょう in the retained selector port; the later たつ choice passed that bounded port but left a reviewer dispute about default reading and example naturalness. Daijisen and JMdict independently recognize native たつ, so no categorical claim that it is invalid or rare is accepted. No frequency conclusion is inferred from priority tags. Both selected kanji readings remain supported by useful compounds: リュウ in 恐竜 and たつ in 竜巻.",
    "dragonMeaningFinding": "The original word-level 竜/辰 ambiguity is retained as a valid captured finding; the optional target is not shipped. The existing kanji-level exclusion remains. This is not a claim that the word selector was fixed.",
    "warmthCollocation": "Keep 友情に篤い: the cited actual Kanjipedia entry explicitly exemplifies 友情に―い. The new short source record is author evidence, not successful independent retrieval. Add only a recognition label to 篤い's Common words item; no unsupported rarity claim.",
    "familyCoverage": "1590250, 1591970 and 1600180 were already in original primary-1.txt. Preserve Grok's unresolved report and supply complete bounded entries for fresh confirmation, rather than describing them as missing dictionary evidence.",
    "navigationAndReuse": "Link the location pronoun ここ, 酸素 and 台風 at substantive comparisons. Link newly available compounds in 厳, 屈 and 帳; update five reused character lists and the stale both-articles statement.",
    "readingAidsAndExamples": "Demonstrate the intransitive が construction in a risk sentence for 窒息, distinguish it from a completed choking event, add つつしむ beside 慎む/謹む and かま beside the kiln spellings, and supply alternate-compound readings. Describe 篤志家's volunteer/supporter glosses as one dictionary sense.",
    "sourceTraceability": "Name the secondary 窮屈 senses and 重篤 comparison family, and include the actual 厳重 family. Existing selected teaching senses and baseline word identities remain unchanged.",
    "processDeviation": "The initial Claude run made up to four concurrent view calls across seven batched responses. Its original noncompliant trace is preserved; a full serial correctness replay is required. GPT and Grok initial traces passed seriality and full shared-article return checks. Failed calls remain explicit.",
    "limits": "Fresh selector and exact package/manifest checks are required. No native-selector, arbitrary-pool, phone, native-speaker or whole-set acceptance is claimed. Optional prose expansion and rare-spelling assertions without evidence are not requirements.",
}
save(ledger_path, ledger)
print(json.dumps({
    "changedArticles": len(changed), "families": len(entries), "newWords": 17,
    "reciprocalPairs": 41, "headerChanges": header_changes,
}, ensure_ascii=False))
