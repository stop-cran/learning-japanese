"""Adapt the inspected native witnesses with independently enumerated B209 cases."""
from pathlib import Path
import json

F = Path(__file__).parent


def replace(source, before, after):
    assert source.count(before) == 1, (before, source.count(before))
    return source.replace(before, after)


def save(name, source):
    path = F / name
    assert not path.exists(), path
    path.write_text(source, "utf-8", newline="\n")


kanji_guards = {
    "恕": ["許", "赦", "宥", "寛", "慈", "仁", "惇", "懇", "恵", "慮"],
    "悌": ["敬", "恭", "尊", "順", "睦", "和", "穏", "安", "寧", "奉"],
    "惇": ["厚", "懇", "誠", "篤", "仁", "慈", "忠", "丹", "信", "真", "恕"],
    "惟": ["思", "考", "慮", "想", "念", "意", "唯", "省", "顧"],
    "惣": ["総", "全", "皆", "凡", "斉", "普"],
    "慧": ["賢", "叡", "哲", "伶", "冴", "敏", "知", "悟", "眼", "恵"],
}
word_guards = {
    "忠恕": ["誠実", "親切", "優しい", "忠実", "仁", "衷心", "亮察", "惇厚"],
    "悌": ["孝行", "尊敬", "尊重", "敬意", "敬う", "恭しい", "素直", "仁"],
    "惇厚": ["誠実", "親切", "優しい", "正直", "素直", "穏やか", "仁", "衷心", "忠恕"],
    "思惟": ["考え", "思想", "考慮", "検討", "発想", "反省", "思う", "考える", "座禅", "禅"],
    "惣菜": ["おかず", "料理"],
    "慧眼": ["叡知", "知恵", "鋭い", "賢い", "利口"],
}
assert len({tuple(sorted((a, b))) for a, others in kanji_guards.items() for b in others}) == 55
assert len({tuple(sorted((a, b))) for a, others in word_guards.items() for b in others}) == 41
save("b209-word-cases.json", json.dumps({
    "directGuards": word_guards, "uniquePairCount": 41,
    "scope": "Literal author-adjudicated label pairs, not generated from installed exclusions. 忠恕/惇厚 is intentionally a red test against draft-v1.",
}, ensure_ascii=False, indent=2) + "\n")

driver = (F / "b208_native_kanji_v3.kt").read_text("utf-8")
driver = replace(driver, "check(all.size == 2061)", "check(all.size == 2067)")
driver = replace(driver, 'val ids = setOf("巴", "巽", "庄", "弘", "彦", "彬")',
                 'val ids = setOf("恕", "悌", "惇", "惟", "惣", "慧")')
start, end = driver.index("        val guards = linkedMapOf("), driver.index("        val neutral = ")
guards = ",\n".join('            "' + c + '" to listOf(' +
                      ", ".join(json.dumps(v, ensure_ascii=False) for v in others) + ")"
                      for c, others in kanji_guards.items())
driver = driver[:start] + (
    "        val guards = linkedMapOf(\n" + guards + "\n        )\n"
    "        val pairs = guards.flatMap { (a, others) -> others.map { b -> listOf(a, b).sorted() } }.distinct()\n"
    "        check(pairs.size == 55)\n"
) + driver[end:]
start, end = driver.index("    val expected = linkedMapOf("), driver.index("    for ((id, keys) in extras)")
driver = driver[:start] + '''    val expected = linkedMapOf(
        "恕" to (listOf("じょ") to emptyList<String>()),
        "悌" to (listOf("てい") to emptyList<String>()),
        "惇" to (listOf("とん") to emptyList<String>()),
        "惟" to (listOf("い") to emptyList<String>()),
        "惣" to (listOf("そう") to emptyList<String>()),
        "慧" to (listOf("けい") to emptyList<String>())
    )
    val extras = mapOf(
        "恕" to setOf("おもいやる"),
        "悌" to setOf("すなお", "やすらか"),
        "惇" to setOf("まこと"),
        "惟" to setOf("おもう", "ただ"),
        "慧" to setOf("かしこい")
    )
''' + driver[end:]
save("b209_native_kanji.kt", driver)
source = (F / "b208_native_kanji_v2.py").read_text("utf-8")
source = source.replace("b208-native-kanji-v2", "b209-native-kanji")
source = source.replace("b208_native_kanji_v2.kt", "b209_native_kanji.kt")
source = source.replace("B208", "B209")
source = replace(source, "assert len(names) == 2061", "assert len(names) == 2067")
source = replace(source, "All eighteen frozen raw readings remain in metadata.",
                 "All nineteen frozen raw readings remain in metadata.")
source = replace(source,
    "No unsupported extra reading is invented as a control; all frozen source readings are protected in the candidate trials.",
    "Protect all frozen keys plus seven explicitly sourced supplemental keys. 悌's two Jitsu 字訓 are conservative safety keys, not new lexical models or frozen readings.")
save("b209_native_kanji.py", source)

driver = (F / "b208_native_words_v2.kt").read_text("utf-8")
start, end = driver.index("    val expected = linkedMapOf("), driver.index("    val newIds = expected.keys")
driver = driver[:start] + '''    val expected = linkedMapOf(
        "忠恕" to ("ちゅうじょ" to setOf("ちゅうじょ")),
        "悌" to ("てい" to setOf("てい")),
        "惇厚" to ("とんこう" to setOf("とんこう")),
        "思惟" to ("しい" to setOf("しい", "しゆい")),
        "惣菜" to ("そうざい" to setOf("そうざい")),
        "慧眼" to ("けいがん" to setOf("けいがん", "えげん"))
    )
''' + driver[end:]
driver = replace(driver, "check(all.size == 5824)", "check(all.size == 5830)")
driver = replace(driver, "check(pairs.size == 24)", "check(pairs.size == 41)")
driver = driver.replace("B208", "B209")
save("b209_native_words.kt", driver)
source = (F / "b208_native_words_v2.py").read_text("utf-8")
source = source.replace("b208-native-words-v2", "b209-native-words")
source = source.replace("b208-word-cases-v2.json", "b209-word-cases.json")
source = source.replace("b208_native_words_v2.kt", "b209_native_words.kt")
source = replace(source, 'assert len(pairs) == cases["uniquePairCount"] == 24',
                 'assert len(pairs) == cases["uniquePairCount"] == 41')
source = replace(source, "assert len(names) == 5824", "assert len(names) == 5830")
source = replace(source,
    "巴 also protects パ/ぱ from separate Pali abbreviation family 2840349. The unsafe unpublished 山彦 question is replaced by 俊彦; the 172-exposure v1 witness remains preserved separately, not repaired.",
    "Protect しゆい for 思惟 and えげん for 慧眼, as documented in complete pinned families and headed publisher entries; no alternate lexical reading is invented from character metadata.")
save("b209_native_words.py", source)
print("Prepared literal B209 native cases: 55 kanji pairs, 41 word pairs, six selected readings per domain.")
