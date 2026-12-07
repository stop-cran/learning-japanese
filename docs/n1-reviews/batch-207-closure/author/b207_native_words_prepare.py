"""Adapt the inspected native word witness to the installed B207 draft."""
from pathlib import Path
import hashlib
import json

F = Path(__file__).parent
guards = {
    "尭尭": ["高い"],
    "峻別": ["区別", "差別"],
    "嵩": ["体積", "容積", "量", "分量", "数", "程度"],
    "嵩む": ["増す", "増える", "増加", "増大", "積もる", "溜まる", "累積", "膨らむ"],
    "分水嶺": ["境", "峠"],
    "巌壁": ["岩", "壁", "巌"],
    "巌": ["岩", "石", "巌壁"],
}
pairs = {tuple(sorted((a, b))) for a, others in guards.items() for b in others}


def replace(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


def write(name, text):
    path = F / name
    assert not path.exists(), name
    path.write_text(text, "utf-8", newline="\n")


write("b207-word-cases.json", json.dumps({
    "batch": 207, "directGuards": guards, "uniquePairCount": len(pairs),
    "scope": "Literal author expectations, independent of runtime exclusions. Some are conservative near-meaning guards rather than unrestricted synonyms.",
    "draftSelectionSha256": hashlib.sha256((F / "b207-draft-v1" / "selection.json").read_bytes()).hexdigest(),
}, ensure_ascii=False, indent=2) + "\n")
harness = (F / "b206_native_words.kt").read_text("utf-8")
start, end = harness.index("    val expected = "), harness.index("        var violations = 0")
harness = harness[:start] + '''    val expected = linkedMapOf(
        "尭尭" to ("ぎょうぎょう" to setOf("ぎょうぎょう")),
        "峻別" to ("しゅんべつ" to setOf("しゅんべつ")),
        "嵩" to ("かさ" to setOf("かさ")),
        "嵩む" to ("かさむ" to setOf("かさむ")),
        "分水嶺" to ("ぶんすいれい" to setOf("ぶんすいれい")),
        "巌壁" to ("がんぺき" to setOf("がんぺき")),
        "巌" to ("いわお" to setOf("いわお", "いわ")),
        "岩" to ("いわ" to setOf("いわ")),
        "峰" to ("みね" to setOf("みね", "ね"))
    )
    val newIds = setOf("尭尭", "峻別", "嵩", "嵩む", "分水嶺", "巌壁", "巌")
    check(all.size == 5819)
    if (args[1] == "reading") {
        var retainedPeakHits = 0
''' + harness[end:]
harness = replace(harness, "                violations += hits",
                  '                if (word == "峰") retainedPeakHits += hits else violations += hits')
harness = replace(harness, 'expected.size, cases, draws, violations).joinToString',
                  'expected.size, cases, draws, violations, retainedPeakHits).joinToString')
harness = replace(harness, "check(pairs.size == 22)", f"check(pairs.size == {len(pairs)})")
harness = replace(harness, "card.word in expected", "card.word in newIds")
harness = harness.replace("B206", "B207")
write("b207_native_words.kt", harness)
runner = (F / "b206_native_words.py").read_text("utf-8")
runner = runner.replace("b206", "b207").replace("== 5812", "== 5819")
runner = replace(runner, '== cases["uniquePairCount"] == 22',
                 f'== cases["uniquePairCount"] == {len(pairs)}')
runner = replace(runner, "The original 15 typing_hint source fields",
                 "The actual typing_hint source fields")
runner = replace(runner, "only four new words'", "only seven new words'")
runner = replace(runner,
    "No alternate whole-word reading was established for these four exact spellings in the reviewed sources. The primary-only protected sets do not prove that unrecorded readings are impossible.",
    "The new 巌 word protects both source-verified いわお and いわ. Retained 峰 also protects ね, separately counted as a pre-existing issue70 diagnostic. Other protected sets contain their source-verified primary reading, not a guarantee that unrecorded readings are impossible.")
runner = replace(runner,
    "An isolated synthetic rejected 孟子/もうし control must expose the documented もうじ in 64/64 draws. This control is never installed or counted as a new word.",
    "These are actual installed articles, with no synthetic replacements. Any new-word protected-reading exposure fails; the pre-existing 峰 diagnostic is reported separately, never called a clean result.")
write("b207_native_words.py", runner)
print(json.dumps({"literalPairs": len(pairs), "wordTargets": 9, "newWords": 7}))
