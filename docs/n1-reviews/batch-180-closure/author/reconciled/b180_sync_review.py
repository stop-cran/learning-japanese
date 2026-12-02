"""Synchronize B180's bounded corrections and fully inspected source additions."""
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

root = Path.cwd()
files = Path(__file__).parent
initial = json.loads((files / "b180-panel-state.json").read_bytes())["snapshot"]
source_dir = root / "docs" / "n1-sources"
ledger_path = source_dir / "batch-180-progress.json"
ledger = json.loads(ledger_path.read_bytes())
assert not ledger["runtimePublished"] and "reviewCorrections" not in ledger
changed = {
    "kanji/暖.md", "kanji/濫.md", "words/伯爵.md", "words/漏らす.md",
    "words/漏る.md", "words/漸次.md", "words/潤う.md", "words/潤む.md",
    "words/濫用.md", "words/煩う.md", "words/煩雑.md",
}


def local(name):
    return root.joinpath(*name.split("/"))


def blob(name):
    return subprocess.check_output(["git", "show", initial + ":" + name])


actual = set(subprocess.check_output(
    ["git", "-c", "core.quotepath=false", "diff", "--name-only", initial,
     "--", "kanji", "words", "strokes"]).decode().splitlines())
assert actual == changed, (actual, changed)
additions = {"words/漸次.md": ["着々"], "words/煩う.md": ["憂慮"]}
for name in sorted(changed):
    before = yaml.safe_load(blob(name).decode().split("---", 2)[1])
    after = yaml.safe_load(local(name).read_text("utf-8").split("---", 2)[1])
    if name in additions:
        assert after["quiz_exclusions"] == before["quiz_exclusions"] + additions[name]
        after["quiz_exclusions"] = before["quiz_exclusions"]
    assert before == after, name
reused = {row["article"] for row in ledger["changedReusedPassages"]}
assert len(reused) == 17
for name in reused - {"kanji/暖.md"}:
    assert blob(name) == local(name).read_bytes(), name
warm_before = '- The other kanji in the common words are [温](温.md), "warm, mild," in 温暖 and [房](房.md), "room; tassel; bunch," in 暖房.'
warm_after = '- The other kanji in the common words are [温](温.md), "warm, mild," in 温暖, [房](房.md), "room; tassel; bunch," in 暖房, and [炉](炉.md), "hearth; furnace," in 暖炉.'
assert blob("kanji/暖.md").count(warm_before.encode()) == 1
assert blob("kanji/暖.md").replace(warm_before.encode(), warm_after.encode()) == local("kanji/暖.md").read_bytes()
ledger["changedReusedPassages"].append({
    "article": "kanji/暖.md", "before": warm_before, "after": warm_after,
})

selection_path = source_dir / "batch-180-jmdict-selection.json"
selection = json.loads(selection_path.read_bytes())
xml_path = source_dir / "batch-180-jmdict.xml"
tree = ET.parse(xml_path).getroot()
existing = {entry.findtext("ent_seq"): entry for entry in tree}
assert len(existing) == 168 and set(selection["entryIds"]) == existing.keys()
canonical_before = {
    identity: ET.canonicalize(ET.tostring(entry, encoding="unicode"), strip_text=True)
    for identity, entry in existing.items()
}
added = {}
for name in ("b180-review-additional-families.xml", "b180-review-quiz-families.xml"):
    for entry in ET.parse(files / name).getroot():
        identity = entry.findtext("ent_seq")
        assert identity not in existing and identity not in added
        added[identity] = entry
assert set(added) == {"1244560", "1540910", "1547390", "1584730", "1597480", "1606220", "1643970"}
all_entries = existing | added
combined = ET.Element(tree.tag, tree.attrib)
combined.extend(all_entries[identity] for identity in sorted(all_entries))
ET.indent(combined, space="  ")
for identity, before in canonical_before.items():
    assert ET.canonicalize(ET.tostring(all_entries[identity], encoding="unicode"), strip_text=True) == before
selection["entryIds"] = sorted(all_entries)
selection["reviewAddedEntryIds"] = sorted(added)
selection["reviewAddedInspection"] = (
    "All seven additional complete families were actually read, including spelling-local priority tags, "
    "all readings and all senses. Five support the quiz comparisons and two check proposed alternative "
    "濫 spellings. The distinct inspected total is 175; the unchanged initial review packet held 168.")
selection["reviewAddedForms"] = {
    "苦痛": "1244560", "憂慮": "1540910", "欲張り": "1547390", "妄想": "1584730",
    "着々": "1597480", "濫伐": "1606220", "濫造": "1643970",
}
for word, identity in selection["reviewAddedForms"].items():
    assert word not in selection["requestedForms"]
    selection["requestedForms"][word] = [identity]
selection["limits"] = (
    "175 complete adopted families inspected: 142 initial, 22 final author additions, four author "
    "follow-up comparisons and seven review additions. Source recognition and priority tags do not "
    "prove unrestricted substitution or frequency. No-match forms are not asserted as JMdict headwords; "
    "言い煩う is separately attested by Digital Daijisen.")
mapping = [row for row in ledger["supportMappings"] if row["article"] == "words/漏らす.md"]
assert len(mapping) == 1 and mapping[0]["senseNumbers"] == [1, 2, 3, 5, 6]
mapping[0]["senseNumbers"] = [1, 2, 3, 4, 5, 6]
for row in ledger["wordQuizAudit"]["directExclusions"]:
    fm = yaml.safe_load((root / "words" / (row["word"] + ".md")).read_text("utf-8").split("---", 2)[1])
    row["exclude"] = fm.get("quiz_exclusions", [])
pairs = {tuple(sorted((row["word"], other)))
         for row in ledger["wordQuizAudit"]["directExclusions"] for other in row["exclude"]}
assert len(pairs) == 52
ledger["wordQuizAudit"]["evidence"] = (
    "52 direct pairs: the initial fifty plus reviewer-identified 漸次/着々 and author-follow-up "
    "煩う/憂慮. Both review-stage additions require actual-initial-metadata full and small-pool "
    "regressions. 煩悩's separately bounded complete 1597-label tier and semantic inspection "
    "are retained, not counted as an exclusion pair.")
ledger["sources"]["dictionaryChecks"] = (
    "All 175 adopted complete families were read: 168 author-stage families and seven review additions. "
    "All original families retain their canonical contents. Related labels, spelling-local tags, "
    "readings and sense restrictions were inspected; this does not certify every historical claim "
    "in unchanged comparison articles.")
ledger.update(status="review corrections; confirmations pending", initialSnapshot=initial)
ledger["authorValidation"]["scope"] = "Pre-review author checks at the initial signed snapshot; later corrections are verified separately."
ledger["authorValidation"]["snapshot"] = initial
ledger["reviewCorrections"] = {
    "changedArticles": sorted(changed),
    "metadataChanges": {
        name: {"quiz_exclusionsAdded": values} for name, values in additions.items()
    },
    "unchangedMetadata": "All identities, titles, readings, levels, tags, written-kanji arrays and kanji quiz metadata; all old direct exclusions retained. Only the two listed word exclusion lists change.",
    "source": "175 complete pinned families and five actual author Daijisen rechecks. The 漏らす footer and support mapping now both include sense 4. 思い煩う is explicitly cited; standalone 煩う has a short literary recognition quotation and 言い煩う is identified as a Daijisen-attested recognition example.",
    "prose": "Aligned 潤う's English subject with its intransitive Japanese; supplied an attested mist/lights collocation for 潤む; added the 繁雑 reading; repaired 暖's constituent note and 伯爵's stray reading space. The 乱用 learning default and rain/roof focus do not claim a frequency measurement or an absolute lexical restriction.",
    "limits": "Original reports, failed accesses and the immutable initial packet remain. Author rechecks are not fresh reviewer fetches. Confirmations, native/device acceptance and publication are not asserted.",
}
external_path = source_dir / "batch-180-external-evidence.json"
external = json.loads(external_path.read_bytes())
checks = json.loads((files / "b180-review-source-checks.json").read_bytes())
assert len(checks["records"]) == 5
external["reviewRechecks"] = checks
external["reviewSpellingEligibility"] = json.loads((files / "b180-review-spelling-inventory.json").read_bytes())
external["reviewFamilyInspection"] = {
    "additionalCompleteFamilies": 7,
    "entryIds": sorted(added),
    "totalDistinctCompleteFamilies": 175,
    "initialReviewPacketFamilies": 168,
    "canonicalOriginalFamiliesUnchanged": 168,
}
last = ""
for name, model in (("claude", "claude-sonnet-5.5"), ("gpt", "gpt-6.2-sol"), ("grok", "grok-4.7")):
    trace = json.loads((files / "b180-review-runs" / (name + "-initial-trace.json")).read_bytes())
    assert trace["dispatchModels"] == trace["responseModels"] == [model]
    assert len(trace["completeSharedArticlesVerified"]) == 30
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
    assert last < trace["firstCall"] <= trace["lastEvent"]
    last = trace["lastEvent"]
preserved = files / "b180-initial-proofs"
assert not preserved.exists(), preserved
payloads = {name: (files / name).read_bytes() for name in (
    "b180-local-proofs.json", "b180-meaning-regressions.json",
    "b180-reverse-kanji.json", "b180-word-reading-proof.json",
    "b180-author-evidence-binding.json",
)}
preserved.mkdir()
for name, payload in payloads.items():
    (preserved / name).write_bytes(payload)
for path, value in ((selection_path, selection), (ledger_path, ledger), (external_path, external)):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
xml_path.write_text(ET.tostring(combined, encoding="unicode") + "\n", "utf-8", newline="\n")
print(json.dumps({"changedArticles": len(changed), "reusedArticles": len(reused),
                  "unchangedReusedArticles": len(reused) - 1, "completeFamilies": len(all_entries),
                  "unchangedCanonicalFamilies": len(canonical_before), "directMeaningPairs": len(pairs)}))
