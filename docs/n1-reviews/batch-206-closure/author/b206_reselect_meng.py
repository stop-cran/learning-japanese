"""Preserve the unsafe proposal and prepare the source-qualified 孟春 replacement."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
RESEARCH = F / "b206-research"
OUT = F / "b206-preselection-v2"
BASE = "12d2748770667f2a39a975d090d441b1b11e4733"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def save(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not subprocess.check_output(["git", "status", "--porcelain"])
assert not OUT.exists()
failure_path = F / "b206-native-preselection-word-reading-v1" / "report.json"
failure = json.loads(failure_path.read_bytes())
assert failure["exitCode"] == 1 and failure["contentBase"] == BASE
stdout = failure_path.with_name("stdout.tsv").read_bytes()
assert sha(stdout) == failure["stdoutSha256"]
assert "result\t5812\t4\t12\t768\t192" in stdout.decode()
old_selection = (RESEARCH / "author-selection.json").read_bytes()
selection = json.loads(old_selection)
assert selection["baseCommit"] == BASE
assert selection["selections"][2]["spelling"] == "孟子"
family_text = (RESEARCH / "families-01.txt").read_text("utf-8")
match = re.search(
    r"^===== Complete pinned JMdict family 1912300; SHA256 ([a-f0-9]{64}) =====\n(.*?)(?=^=====)",
    family_text, re.S | re.M,
)
assert match
family = match.group(2).removesuffix("\n").encode()
assert sha(family) == match.group(1)
entry = ET.fromstring(family)
assert [n.text for n in entry.findall("k_ele/keb")] == ["孟春"]
assert [n.text for n in entry.findall("r_ele/reb")] == ["もうしゅん"]
assert not entry.findall("k_ele/ke_inf") and not entry.findall("r_ele/re_inf")
assert not entry.findall("k_ele/ke_pri") and not entry.findall("r_ele/re_pri")
assert not entry.findall("sense")[0].findall("misc")
assert entry.findall("sense")[1].findtext("misc") == "obsolete term"
manifest = json.loads((ROOT / "manifest.json").read_bytes())
assert "words/孟春.md" not in manifest["files"]
assert "words/もうしゅん.md" not in manifest["files"]
assert "kanji/春.md" in manifest["files"]
selection["selections"][2] = {
    "kanji": "孟", "article": "words/孟春.md", "spelling": "孟春", "reading": "もうしゅん",
    "entryId": "1912300", "senseNumber": 1, "kind": "on", "rawReading": "モウ",
    "reason": "The only qualifying tagged family, 孟子/1912280 (news2), is unsafe in the unchanged native bare-word reading selector: it necessarily offers the attested historical もうじ as wrong. Select untagged, unflagged 孟春/1912300 sense1, beginning of spring, with an explicit Daijisen allocation of 孟 as beginning and existing 春/シュン. Preserve the separate obsolete lunar-first-month sense as qualified historical context, not a second primary sense or Gregorian-January equivalence.",
}
selection["cards"]["孟"]["sourceOnly"]["ミョウ"] = (
    "Frozen KANJIDIC2 reference reading. The selected 孟春 example uses モウ; do not invent another allocation."
)
for c, additions in {
    "嬉": list("享娯戯"),
    "孟": list("兄姉先"),
    "宏": list("展膨泰鴻"),
    "宥": list("甘免容静寧泰平寂閑"),
}.items():
    selection["cards"][c]["quiz_exclusions"] += additions
    assert len(set(selection["cards"][c]["quiz_exclusions"])) == len(selection["cards"][c]["quiz_exclusions"])
selection["selectionRevision"] = {
    "previousSelectionSha256": sha(old_selection),
    "failedWordProbeSha256": sha(failure_path.read_bytes()),
    "failedWordProbeStdoutSha256": sha(stdout),
    "replacementFamilySha256": sha(family),
    "replacementPublisher": "https://kotobank.jp/word/%E5%AD%9F%E6%98%A5-644964",
    "rootCause": "ReadingOptions.mutations(もうし) yields exactly もし and もうじ; generated.take(2) adds both before corpus candidates. Meaning exclusions and Type-only alternatives do not filter this path.",
    "scope": "A support-word selection repair, not an app bug fix, release approval or a claim that 孟子 is linguistically invalid.",
}
selection["processRulings"].append(
    "Ruling: replace the native-unsafe tagged 孟子 support with untagged 孟春 under the existing justified-fallback route. Keep the failed proposal and exact old-reading source; no waiver, metadata deletion, reading falsification or app change."
)
selection["status"] = "Revised private selection; replacement native probe and independent acceptance pending."
selection["limits"] = [
    "No learner files published; no independent review has accepted this selection.",
    "Accepted counts remain1055 delivered /173 absent. Five proposed cards receive no delivery credit.",
    "The earlier kanji reading preflight used identical reading selections/donors but the earlier meaning-exclusion lists. Final candidate native gates remain required.",
    "Full author comparison reads cover84 distinct complete JMdict families,28 word articles and70 kanji articles; 春 and 鴻 were additionally read. Additional seasonal context will be captured separately.",
    "Sources and current labels motivate conservative direct exclusions; these are not assertions of unrestricted lexical substitution.",
    "No frequency measurement, native-speaker certification, Android/phone/font acceptance or arbitrary learned-pool proof."
]
OUT.mkdir()
save(RESEARCH / "author-selection-v2.json", selection)
proposed = json.loads((F / "b206-preselection" / "proposed-words.json").read_bytes())
assert proposed.pop("孟子")["reading"] == "もうし"
proposed["孟春"] = {
    "word": "孟春", "reading": "もうしゅん", "title": "PRIVATE reading-only fixture",
    "type": "kango", "kanji": ["孟", "春"], "tags": [],
}
save(OUT / "proposed-words.json", proposed)
source = (F / "b206_probe_word_reading.py").read_text("utf-8")
changes = {
    'OUT = F / "b206-native-preselection-word-reading-v1"':
        'OUT = F / "b206-native-preselection-word-reading-v2"',
    'harness = (F / "b206_probe_word_reading.kt").read_bytes()':
        'harness = (F / "b206_probe_word_reading-v2.kt").read_bytes()',
    'proposed_path = F / "b206-preselection" / "proposed-words.json"':
        'proposed_path = F / "b206-preselection-v2" / "proposed-words.json"',
    '"pinFamilies": ["2247960", "1912280", "1277960", "1540250"]':
        '"pinFamilies": ["2247960", "1912300", "1277960", "1540250"]',
    '"supplemental": "Nikkoku\'s explicitly old 孟子/もうじ is conservatively protected in the unqualified written-form question."':
        '"supplemental": "The native-unsafe 孟子 proposal is absent. 孟春 uses1912300 sense1 and the inspected Daijisen heading; its obsolete month sense is not an alternate reading."',
    '"sourceCaptureReuse":':
        '"selectionRevisionSha256": sha((F / "b206-research" / "author-selection-v2.json").read_bytes()),\n'
        '    "priorFailedProbeSha256": sha((F / "b206-native-preselection-word-reading-v1" / "report.json").read_bytes()),\n'
        '    "sourceCaptureReuse":',
}
for old, new in changes.items():
    assert source.count(old) == 1, old
    source = source.replace(old, new)
harness = (F / "b206_probe_word_reading.kt").read_text("utf-8")
old = '"孟子" to ("もうし" to setOf("もうし", "もうじ"))'
assert harness.count(old) == 1
harness = harness.replace(old, '"孟春" to ("もうしゅん" to setOf("もうしゅん"))')
harness = harness.replace(
    '    check(all.size == 5812)',
    '    check(all.size == 5812)\n    check("孟子" !in byWord && "孟春" in byWord)',
)
for name, text in (("b206_probe_word_reading-v2.kt", harness),
                   ("b206_probe_word_reading-v2.py", source)):
    assert not (F / name).exists()
    (F / name).write_text(text, "utf-8", newline="\n")
save(OUT / "reselection.json", selection["selectionRevision"])
print(json.dumps({"replaced": "孟子", "selected": "孟春", "newWords": len(proposed),
                  "published": False}, ensure_ascii=False))
