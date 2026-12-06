"""Adapt the inspected native harnesses without changing app implementation."""
from pathlib import Path
import hashlib
import json

F = Path(__file__).parent


def write(name, text):
    path = F / name
    assert not path.exists(), name
    path.write_text(text, "utf-8", newline="\n")


def replace(source, old, new):
    assert source.count(old) == 1, old
    return source.replace(old, new)


kanji_guards = {
    "奎": list("星"),
    "嬉": list("喜悦愉歓楽幸快慶興朗遊享娯戯"),
    "孟": list("長伯初始序緒頭元兄姉先"),
    "宏": list("広大巨壮拡寛博洪展膨泰鴻"),
    "宥": list("許赦慰鎮寛緩穏和安甘免容静寧泰平寂閑"),
}
word_guards = {
    "奎": ["星"],
    "孟春": ["春", "一月"],
    "宏壮": ["壮大", "広い", "広々", "立派", "大層", "グランド", "膨大", "大きい", "大きな", "大", "豪華", "見事", "すばらしい"],
    "宥める": ["慰める", "鎮める", "落ち着く", "冷静", "許す", "寛大"],
}
for kind, guards, count in (("kanji", kanji_guards, 56), ("word", word_guards, 22)):
    pairs = {tuple(sorted((a, b))) for a, others in guards.items() for b in others}
    assert len(pairs) == count
    record = {
        "batch": 206, "directGuards": guards, "uniquePairCount": count,
        "scope": "Literal author expectations from complete compared articles and sources, not derived from runtime quiz_exclusions. Some are conservative near-meaning guards, not universal synonyms.",
        "authorDecisionsSha256": hashlib.sha256((F / "b206-research" / "author-decisions.json").read_bytes()).hexdigest(),
    }
    write(f"b206-{kind}-cases.json", json.dumps(record, ensure_ascii=False, indent=2) + "\n")

word_harness = (F / "b205_native_words.kt").read_text("utf-8")
start, end = word_harness.index("    val expected = "), word_harness.index("    check(all.size")
expected = '''    val expected = linkedMapOf(
        "奎" to ("けい" to setOf("けい")),
        "孟春" to ("もうしゅん" to setOf("もうしゅん")),
        "宏壮" to ("こうそう" to setOf("こうそう")),
        "宥める" to ("なだめる" to setOf("なだめる"))
    )
'''
word_harness = word_harness[:start] + expected + word_harness[end:]
word_harness = replace(word_harness, "check(all.size == 5808)", '''check(all.size == 5812)
    check("孟子" !in byWord && "孟春" in byWord)
    check(!hasReadingToLearn(byWord.getValue("うれしい").word, byWord.getValue("うれしい").reading))''')
word_harness = replace(word_harness, '    if (args[1] == "reading") {', '''    if (args[1] == "reading") {
        val rejected = WordCard("孟子", "もうし", "Mencius", "kango", listOf("孟", "子"), listOf("kango", "proper-noun"))
        var controlHits = 0
        repeat(64) { seed ->
            val options = WordQuizBuilder.options(rejected, all + rejected, WordDirection.Reading, Random(seed))
            if (options.any { it.word == "もうじ" }) controlHits++
        }
        check(controlHits == 64)
        println(listOf("sensitivity", "孟子", "もうじ", 64, controlHits).joinToString("\\t"))
''')
word_harness = replace(word_harness, "check(pairs.size == 37)", "check(pairs.size == 22)")
word_harness = word_harness.replace("B205", "B206")
write("b206_native_words.kt", word_harness)
word_runner = (F / "b205_native_words.py").read_text("utf-8")
for old, new in {
    'OUT = F / "b205-native-words-v2"': 'OUT = F / "b206-native-words"',
    '"b205-word-cases-v2.json"': '"b206-word-cases.json"',
    '"b205_native_words.kt"': '"b206_native_words.kt"',
    '== cases["uniquePairCount"] == 37': '== cases["uniquePairCount"] == 22',
    "assert len(names) == 5808": "assert len(names) == 5812",
    "only seven new words'": "only four new words'",
    '"喬木/たかぎ is a separate place-name identity used conservatively in the forbidden-wrong reading inventory.",':
        '"No alternate whole-word reading was established for these four exact spellings in the reviewed sources. The primary-only protected sets do not prove that unrecorded readings are impossible.",\n'
        '        "An isolated synthetic rejected 孟子/もうし control must expose the documented もうじ in 64/64 draws. This control is never installed or counted as a new word.",',
}.items():
    word_runner = replace(word_runner, old, new)
write("b206_native_words.py", word_runner)

meaning_runner = (F / "b205_native_meaning.py").read_text("utf-8")
meaning_runner = replace(meaning_runner, '"b205-kanji-cases.json"', '"b206-kanji-cases.json"')
meaning_runner = replace(meaning_runner, "assert len(pairs) == 29", "assert len(pairs) == 56")
meaning_runner = meaning_runner.replace('"b205_native_meaning.kt"', '"b206_native_meaning.kt"')
meaning_runner = meaning_runner.replace('"B205"', '"B206"')
meaning_runner = meaning_runner.replace('"b205-native-meaning"', '"b206-native-meaning"')
meaning_runner = meaning_runner.replace('"b205-native-meaning-effective.py"', '"b206-native-meaning-effective.py"')
meaning_runner = replace(meaning_runner, "Literal29-pair author expectations", "Literal56-pair author expectations")
write("b206_native_meaning.py", meaning_runner)

checks = (F / "b205_checks.py").read_text("utf-8")
checks = checks.replace("b205", "b206").replace("B205", "B206").replace("batch-205", "batch-206")
checks = replace(checks, 'source.replace(\'"202"\', \'"205"\')', 'source.replace(\'"202"\', \'"206"\')')
checks = replace(checks, '"b206-native-source-preselection-v1"', '"b205-native-source-preselection-v1"')
checks = replace(checks, '\'("叶える", "叶う", "快哉", "啄木", "喬木", "嘉納", "圭角")\'',
                 '\'("奎", "孟春", "宏壮", "宥める")\'')
old_capture = '    expected = F / f"b206-{label}-render" / "results.json"\n'
new_capture = old_capture + '''    source = source.replace(
        '            for table in page.locator("main table").all():',
        '            for table_index, table in enumerate(page.locator("main table").all()):')
    source = source.replace(
        '                table.evaluate("(t) => {t.scrollLeft=0;}")',
        '                if label == "mobile" and reach["max"] > 0:\\n'
        '                    edge = out / f"{label}-{i:02d}-table-{table_index:02d}.png"\\n'
        '                    table.screenshot(path=str(edge))\\n'
        '                    facts["tables"][table_index]["rightEdgeCapture"] = edge.name\\n'
        '                    facts["tables"][table_index]["rightEdgeSha256"] = hashlib.sha256(edge.read_bytes()).hexdigest()\\n'
        '                table.evaluate("(t) => {t.scrollLeft=0;}")')
'''
checks = replace(checks, old_capture, new_capture)
write("b206_checks.py", checks)
print("Prepared literal 56-pair kanji and 22-pair word expectations and isolated B206 runners.")
