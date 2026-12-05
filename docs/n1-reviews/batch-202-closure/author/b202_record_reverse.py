"""Record only the inspected B202 reverse-reading safeguard and source addendum."""
from pathlib import Path
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET

root, files = Path.cwd(), Path(__file__).parent
folder = root / "docs/n1-sources"
path = folder / "batch-202-progress.json"
ledger = json.loads(path.read_bytes())
assert "reusedDistractorChanges" not in ledger
base = ledger["baseCommit"]
old = subprocess.check_output(["git", "show", f"{base}:kanji/布.md"]).decode("utf-8").replace("\r\n", "\n")
new = (root / "kanji/布.md").read_bytes().decode("utf-8").replace("\r\n", "\n")
edits = [
    ("distractors: [市, 師, 希]", "distractors: [右, 左, 内]"),
    ("## Notes\n\n", "## Notes\n\n- Compare the lower parts: [右](右.md) has 口, [左](左.md) has 工,\n"
     "  and 布 has 巾. [内](内.md) lacks the crossing strokes above the frame.\n"),
]
expected = old
for before, after in edits:
    assert expected.count(before) == 1
    expected = expected.replace(before, after, 1)
assert expected == new
sha = lambda raw: hashlib.sha256(raw).hexdigest()
for before, after in edits:
    ledger["changedReusedPassages"].append({
        "article": "kanji/布.md", "before": before, "after": after,
        "reason": "Bounded safeguard for newly drawable attested 布/の through 之; retain all source readings, quiz selection, levels, identity and exclusions.",
        "baseGitSha256": sha(old.encode("utf-8")),
        "draftNormalizedSha256": sha(new.encode("utf-8")),
    })
ledger["reusedDistractorChanges"] = {
    "kanji/布.md": {
        "before": ["市", "師", "希"], "after": ["右", "左", "内"],
        "reason": "The original comparisons are absent from Starter. New holder 之 exposes valid 布/の (JMdict2671670) there. Three inspected Starter shape comparisons fill the reading slots without modifying source metadata. Right/left share the crossed top; 内 contrasts the frame.",
    },
}
ledger["sources"]["reusedReadingSafetyAdditions"] = {"布": ["の"]}
source = files / "b202-research/guard-sources"
packet = (source / "families.xml").read_bytes()
selection = json.loads((source / "selection.json").read_bytes())
ids = [e.findtext("ent_seq") for e in ET.fromstring(packet)]
assert ids == selection["entryIds"] == ["1335830", "1433030", "2671670"]
assert sha(packet) == selection["xmlSha256"]
selection["inspection"] = {
    "completeFamiliesRead": 3, "knownCompleteFamiliesRead": ids, "pendingEntryIds": [],
    "scope": "Full exact families inspected in tool output: 重ねる repetition sense2; 通る ordinary route/passage sense1 and all other senses/rare alternative spellings; 幅/布 の cloth-breadth unit after native numerals with no form flags.",
}
for name in ("batch-202-guard-jmdict.xml", "batch-202-guard-selection.json"):
    assert not (folder / name).exists()
(folder / "batch-202-guard-jmdict.xml").write_bytes(packet)
(folder / "batch-202-guard-selection.json").write_text(
    json.dumps(selection, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
ledger["dictionaryPackets"].append({
    "selection": "batch-202-guard-selection.json", "xml": "batch-202-guard-jmdict.xml",
})
ledger["sources"]["jmdictGuardInspection"] = selection["inspection"]
manifest = json.loads((root / "manifest.json").read_bytes())
ledger["draftOnlyAccounting"]["fileMapEntries"] = len(manifest["files"])
ledger["draftOnlyAccounting"]["runtimeFiles"] = sum(
    len(section) for section in manifest.values() if isinstance(section, dict))
ledger["reverseReadingRepair"] = {
    "initialContentVersion": "ff1da332dfd3f857",
    "initialProof": "b202-reverse-kanji-initial.json",
    "preservedDraft": "b202-before-reverse-repair",
    "plan": "b202-reverse-plan.json",
    "nativeRed": "b202-native-reading/initial-red/report.json",
    "observed": "Native c253e650 reading selector offered の incorrectly in 47/64 Starter+布+之 draws for ぬの; zero in the other19 prompt/pool cases.",
    "change": "Only 布's three distractors and a shape comparison note; two B202 metadata citation additions accompany three complete inspected supplemental families.",
    "nameOnlyLimit": "Reverse 尚/なり through 也 is KANJIDIC2 nanori-only and stays outside on/kun acceptance; no name-reading approval.",
    "limits": "Initial red and proposed exact reachability are recorded; post-edit green gates/review are not yet claimed. Arbitrary pools and Android device behavior remain outside these proofs.",
}
path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n",
                "utf-8", newline="\n")
print(json.dumps({
    "changedReusedArticles": len({r["article"] for r in ledger["changedReusedPassages"]}),
    "dictionaryFamilies": 32, "runtimeFiles": ledger["draftOnlyAccounting"]["runtimeFiles"],
    "contentVersion": manifest["contentVersion"],
}, ensure_ascii=False))
