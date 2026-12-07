"""Adapt the already inspected bounded native drivers without editing old evidence."""
from pathlib import Path
import hashlib
import json

F = Path(__file__).parent


def replace(source, old, new):
    assert source.count(old) == 1, (old, source.count(old))
    return source.replace(old, new)


def write(name, text):
    target = F / name
    assert not target.exists(), target
    target.write_text(text, "utf-8", newline="\n")


word_guards = {
    "巴": ["渦", "模様", "柄", "家紋"],
    "巽位": [],
    "庄屋": [],
    "広報": ["宣伝", "広告", "発表", "公表", "通知", "報告", "情報", "知らせ",
           "連絡", "リポート", "レポート"],
    "山彦": ["響き", "響く"],
    "文質彬彬": ["均衡", "平衡", "バランス", "釣り合う", "教養", "優雅"],
}
assert sum(map(len, word_guards.values())) == 23
write("b208-word-cases.json", json.dumps({
    "batch": 208, "directGuards": word_guards, "uniquePairCount": 23,
    "scope": "Literal author expectations, not extracted from runtime declarations. Conservative near-meaning label guards do not establish unrestricted synonyms.",
    "draftSelectionSha256": hashlib.sha256(
        (F / "b208-draft-v1" / "selection.json").read_bytes()).hexdigest(),
}, ensure_ascii=False, indent=2) + "\n")

source = (F / "b207_native_words_v3.kt").read_text("utf-8")
start = source.index("    val expected = linkedMapOf(")
end = source.index("    check(all.size", start)
source = source[:start] + '''    val expected = linkedMapOf(
        "巴" to ("ともえ" to setOf("ともえ", "ぱ", "パ")),
        "巽位" to ("そんい" to setOf("そんい")),
        "庄屋" to ("しょうや" to setOf("しょうや")),
        "広報" to ("こうほう" to setOf("こうほう")),
        "山彦" to ("やまびこ" to setOf("やまびこ", "やまひこ")),
        "文質彬彬" to ("ぶんしつひんぴん" to setOf("ぶんしつひんぴん"))
    )
    val newIds = expected.keys
''' + source[end:]
source = replace(source, "check(all.size == 5818)", "check(all.size == 5824)")
source = replace(source, "        var retainedPeakHits = 0\n", "")
source = replace(source, 'if (word == "峰") retainedPeakHits += hits else violations += hits',
                 "violations += hits")
source = replace(source, "draws, violations, retainedPeakHits)", "draws, violations)")
source = replace(source, "check(pairs.size == 21)", "check(pairs.size == 23)")
source = replace(source, "Literal B207 word-meaning pairs", "Literal B208 word-meaning pairs")
write("b208_native_words.kt", source)

source = (F / "b207_native_words_v3.py").read_text("utf-8")
source = source.replace('b207-native-words-v3', 'b208-native-words-v1')
source = replace(source, "b207-word-cases-v2.json", "b208-word-cases.json")
source = replace(source, "b207_native_words_v3.kt", "b208_native_words.kt")
source = replace(source, 'cases["uniquePairCount"] == 21', 'cases["uniquePairCount"] == 23')
source = replace(source, "len(names) == 5818", "len(names) == 5824")
start = source.index('    "limits": [')
end = source.index("\n    ],", start) + len("\n    ],")
source = source[:start] + '''    "limits": [
        "Exact native WordCard, hasReadingToLearn, WordOption, WordQuizBuilder and ReadingOptions fragments.",
        "A six-value WordDirection compile stand-in supplies identities, not scheduling, gating or UI properties.",
        "Python YAML serialization supplies all eleven WordCard constructor fields, including actual typingAlternatives; not the native importer/entity/database path.",
        "The actual typing_hint source fields are not consumed by these selectors; no typed-answer claim.",
        "Meaning counterfactual removes only six new words' direct exclusions from the same current corpus, not an earlier published snapshot.",
        "Meaning pairs use both directions, two partial-pool orders and two full-pool orders, with 64 seeds; three safe choices are not four-choice availability.",
        "Reading includes both full-pool orders, a stocked small pool, an undersized pool and every actual protected-alternative holder with two neutral words.",
        "巴 also protects パ/ぱ from separate Pali abbreviation family 2840349; 山彦 protects Nikkoku's recorded やまひこ.",
        "All six new questions fail on any sampled protected-reading exposure. No retained word is recertified.",
        "Finite JVM witnesses, not exhaustive random, arbitrary-pool, full-app, Android, device, font or linguistic certification."
    ],''' + source[end:]
write("b208_native_words.py", source)

source = (F / "b207_native_kanji_v2.kt").read_text("utf-8")
source = replace(source, "check(all.size == 2055)", "check(all.size == 2061)")
source = replace(source, 'val ids = setOf("尭", "峻", "嵩", "嶺", "巌")',
                 'val ids = setOf("巴", "巽", "庄", "弘", "彦", "彬")')
start = source.index("        val guards = linkedMapOf(")
end = source.index("\n        val pairs", start)
source = source[:start] + '''        val guards = linkedMapOf(
            "巴" to listOf("渦", "紋", "模", "柄"),
            "巽" to listOf("譲", "恭", "敬", "風"),
            "庄" to listOf("村", "郷", "荘", "邸", "家", "宅", "舎", "居", "屋"),
            "弘" to listOf("宏", "広", "大", "巨", "壮", "拡", "寛", "博", "洪", "展", "膨", "泰", "鴻", "普", "幅", "敷", "頒"),
            "彦" to listOf("男", "子", "児", "童", "坊", "若", "幼", "稚", "郎", "紳", "雄", "優", "俊", "英", "秀", "傑"),
            "彬" to listOf("淑", "雅", "優", "品", "精", "麗", "美", "穏", "和", "睦", "明", "趣")
        )''' + source[end:]
start = source.index('    val control = args.getOrNull(2)')
end = source.index("    val byId = cards.associateBy", start)
source = source[:start] + "    val cards = all.map { it.reading }\n" + source[end:]
start = source.index("    val expected = linkedMapOf(")
end = source.index("    var cases = 0", start)
source = source[:start] + '''    val expected = linkedMapOf(
        "巴" to (emptyList<String>() to listOf("ともえ")),
        "巽" to (listOf("そん") to emptyList<String>()),
        "庄" to (listOf("しょう") to emptyList<String>()),
        "弘" to (listOf("こう") to emptyList<String>()),
        "彦" to (emptyList<String>() to listOf("ひこ")),
        "彬" to (listOf("ひん") to emptyList<String>())
    )
    val extras = emptyMap<String, Set<String>>()
''' + source[end:]
source = replace(source, "if (!control) check(!earlyForbidden)", "check(!earlyForbidden)")
source = replace(source, "check(promptCount == 7)", "check(promptCount == 6)")
write("b208_native_kanji.kt", source)

source = (F / "b207_native_kanji_v2.py").read_text("utf-8")
source = source.replace("B207", "B208")
source = source.replace("b207-native-kanji-v2", "b208-native-kanji-v1")
source = source.replace("b207_native_kanji_v2.kt", "b208_native_kanji.kt")
source = replace(source, "len(names) == 2055", "len(names) == 2061")
start = source.index("control = None")
end = source.index("result = subprocess.run(command, capture_output=True, timeout=180)", start)
source = source[:start] + source[end:]
source = replace(source, '"exitCode": result.returncode, "control": control,',
                 '"exitCode": result.returncode,')
start = source.index('    "limits": [')
end = source.index("\n    ],", start) + len("\n    ],")
source = source[:start] + '''    "limits": [
        "Actual core FrontMatter, ReadingCard, ReadingKey, KanjiReadingQuiz and QuizBuilder; no candidate selector reimplementation or header substitution.",
        "The hash-bound previously built core JAR is reused after source-tree checks, not a new whole-app build.",
        "Six selected raw readings make six queued keys. All eighteen frozen raw readings remain in metadata.",
        "No unsupported extra reading is invented as a control; all frozen source readings are protected in the candidate trials.",
        "Reading covers 64 seeds in All, cumulative N1, Starter plus target, and each source-reading-holder pool. Donor enumeration is bounded to present preferred donors.",
        "Meaning covers literal direct pairs in two partial-pool orders and two full-pool orders. Sparse pools legitimately offer fewer choices.",
        "No UI, importer, Room, scheduler, font, physical-device or exhaustive semantic/random guarantee."
    ],''' + source[end:]
source = replace(source, 'if control:\n    print("CONTROL", *control["resultLines"], "exit", control["exitCode"])\n', "")
write("b208_native_kanji.py", source)

print("Prepared B208 native drivers: six kanji keys, six word questions, 23 literal word pairs.")
